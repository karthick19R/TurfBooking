from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete,update
from turfbooking.models.turf import Turf
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from turfbooking.schemas.turf import createTurf,updateTurf,TurfResponse

class TurfRepository:
    async def getall(self,db:AsyncSession):
        try:
            data = await db.execute(select(Turf))
            result = data.scalars().all()
            return result
        except Exception as e:
            raise
    async def getturf(self,id:int,db:AsyncSession):
        try:
            data = await db.execute(select(Turf).where(Turf.id == id))
            result = data.scalar_one_or_none()
            return result
        except Exception as e:
            raise

    async def addturf(self,data:createTurf,db:AsyncSession) -> Turf:
        try:
            turf = Turf(**data.model_dump())
            print(turf.is_open)
            db.add(turf)
            await db.commit()
            await db.refresh(turf)
            return turf
        except IntegrityError as e:
            print("Error in addturf function")
            await db.rollback()
            raise
    
    async def updateTurfStatus(self,id:int,data:updateTurf,db:AsyncSession):
        try:
            turf = await db.execute(select(Turf).where(Turf.id == id))
            turf = turf.scalar_one_or_none()
            if turf is None:
                raise HTTPException(
                    status_code=404,
                    detail ={"success":False,"msg":"Turf not found"}
                )
            turf.is_open=data.is_open
            await db.commit()
            await db.refresh(turf)
            return turf
        except IntegrityError as e:
            print("Error in Updateturf function")
            await db.rollback()
            raise
        except Exception as e:
            print("Error in updateturf function")
            await db.rollback()
            raise

    async def deleteTurf(self,id:int,db:AsyncSession):
        try:
            turf = await db.execute(select(Turf).where(Turf.id == id))
            turf=turf.scalar_one_or_none()
            if turf is None:
                raise HTTPException(
                    status_code = 404,
                    detail ={"success":False,"msg":"Turf not found"}
                )
            await db.delete(turf)
            await db.commit()
            return turf
        except IntegrityError as e:
            print("Error in deleteturf function")
            await db.rollback()
            raise
        except Exception as e:
            print("Error in deleteturf function")
            await db.rollback()
            raise
