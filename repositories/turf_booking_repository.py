from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.models.turf import Turf
from turfbooking.models.user import User
from sqlalchemy import select, delete,update
from turfbooking.models.turfslots import TurfSlots
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from turfbooking.schemas.slot import addslot,bookresult,slotResult,SlotListResponse,UpdateStatusValidator
from fastapi import HTTPException
from sqlalchemy.orm import selectinload
from datetime import datetime, timezone

now = datetime.now(timezone.utc).replace(tzinfo=None)


class TurfSlotRepository:
    async def checkavaiable(self,turf_id: int,time: datetime,db: AsyncSession) -> TurfSlots | None:
        try:
            result = await db.execute(
                select(TurfSlots)
                .where(TurfSlots.turf_id == turf_id)
                .where(TurfSlots.slot_time == time)
            )
            return result.scalar_one_or_none()
        except IntegrityError as e:
            raise HTTPException(
                status_code=404,
                detail="turf not found")
        except Exception as e:
            print("Error in TurfSlotRepository")
            raise

    async def bookslot(self,data:addslot,db:AsyncSession):
        try:
            result = await db.execute(
                select(Turf).where(Turf.id == data.turf_id)
            )
            turf = result.scalar_one_or_none()
            if not turf:
                raise HTTPException(
                    status_code=404,
                    detail="Turf not found"
                )
            if not turf.is_open:
                raise HTTPException(
                    status_code=400,
                    detail="Turf is closed"
                )
            # if data.slot
            slot = TurfSlots(**data.model_dump())
            db.add(slot)
            await db.commit()
            await db.refresh(slot)
            print(slot)
            return slot
        except IntegrityError as e:
            print("IntegrityError")
            await db.rollback()
            if "unique_turf_slot" in str(e.orig):
                raise HTTPException(
                    status_code=409,
                    detail="This slot is already booked"
                )
            raise HTTPException(
                    status_code=409,
                    detail="Turf is closed"
                )
        except Exception as e:
            raise


    async def get_all_booked_slots(self,db: AsyncSession) -> SlotListResponse:
        try:
            result = await db.execute(
                select(TurfSlots)
                .options(
                    selectinload(TurfSlots.turf),
                    selectinload(TurfSlots.user)
                )
                .where(TurfSlots.status == "booked")
                .order_by(TurfSlots.slot_time)
            )
            return result.scalars().all()
        except IntegrityError as e:
            print("Inegerity erro rin getallbookedslots")
            raise HTTPException(
                status_code=400,
                detail="Error in database"
            )
        except Exception as e:
            print("Error in getallbookedslots",e)
            raise

    async def updatestatus(self, data: UpdateStatusValidator, db: AsyncSession):
        try:
            result = await db.execute(
                select(TurfSlots).where(TurfSlots.id == data.id)
            )
            slot = result.scalar_one_or_none()

            if slot is None:
                raise HTTPException(status_code=404,detail="Booking id not found")
            slot.status = data.status
            await db.commit()
            await db.refresh(slot)
            return slot 

        except IntegrityError:
            await db.rollback()
            print("Integrity Error in updatestatus of TurfSlotRepository")
            raise
    async def getuserbooings(self,user_id:int,Adb = AsyncSession):
        try:
            user = await Adb.get(User,user_id)
            if user is None:
                raise HTTPException(status_code=404,detail="User not found")
            completed_bookings = await Adb.execute(select(TurfSlots).where(TurfSlots.user_id == user_id).where(TurfSlots.status == "completed"))
            bookings = await Adb.execute(select(TurfSlots).where(TurfSlots.user_id == user_id).where(TurfSlots.status == "booked"))
            if completed_bookings is not  None:
                completed_bookings=completed_bookings.scalars().all()
            if bookings is not  None:
                bookings=bookings.scalars().all()
            return {
                    "completed":completed_bookings,
                    "Booked":bookings
            }
        except IntegrityError as e:
            print("IntegrityError in turf booking repository")
            raise HTTPException(
                status_code=400,
                detail =str(e)
            )
        except Exception as e:
            print("Exception in turf booking repository",str(e))
            raise
    async def bookbulkslot(self, data: list[addslot], db: AsyncSession):
        try:
            if not data:
                raise HTTPException(status_code=400, detail="No slots provided")
            turf_id = data[0].turf_id
            result = await db.execute(
                select(Turf).where(Turf.id == turf_id)
            )
            turf = result.scalar_one_or_none()
            if not turf:
                raise HTTPException(status_code=404, detail="Turf not found")
            if not turf.is_open:
                raise HTTPException(status_code=400, detail="Turf is closed")
            slots = []
            for slot_data in data:
                if slot_data.slot_time < now:
                    raise HTTPException(
                        status_code=400,
                        detail={
                            "success": False,
                            "data": "Cannot book slots in the past"
                        }
        )
            for slot_data in data:
                if slot_data.turf_id != turf_id:
                    raise HTTPException(
                        status_code=400,
                        detail={"success":False,"data":"All slots must belong to the same turf"}
                    )
                slot = TurfSlots(**slot_data.model_dump())
                slots.append(slot)
            db.add_all(slots)
            await db.commit()
            for slot in slots:
                await db.refresh(slot)
            return slots
        except IntegrityError as e:
            await db.rollback()
            msg = str(e.orig)
            detail = msg.split("DETAIL:")[-1].strip() if "DETAIL:" in msg else msg
            raise HTTPException(
                status_code=409,
                detail={
                    "success": False,
                    "data": detail
                }
            )
        except Exception as e:
            raise