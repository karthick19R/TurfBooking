from fastapi import APIRouter,Depends,HTTPException
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.controller.slot_booking_controller import TurfSlotBooking
from turfbooking.dependency.async_getdb import get_db
from turfbooking.service.jwtdependency import get_token_user_id
from turfbooking.schemas.slot import addslot,bookresult,slotResult,SlotListResponse,UpdateStatusValidator,availablevalidate
router = APIRouter(prefix="/slot",tags=["slots"])
control = TurfSlotBooking()

@router.get("/availability",response_model=availablevalidate)
async def checkavaiable(turf_id:int,time:datetime,db:AsyncSession=Depends(get_db)):
    try:
        return await control.checkavaiable(turf_id,time,db)
    except HTTPException as e:
        print("HTTPException in checkavailable")
        raise
    except Exception as e:
        print("Execption in checkavaiable")
        raise

@router.post("/book",response_model=slotResult)
async def bookslot(data:addslot,db:AsyncSession=Depends(get_db)):
    try:
        return await control.bookslot(data,db)
    except:
        raise
@router.get("/all",response_model=SlotListResponse)
async def getallbookedslots(db:AsyncSession=Depends(get_db)):
    try:
        return await control.getallbookedslots(db)
    except:
        print("Exception in getallbookedslots router")
        raise
@router.put("/status")
async def updateStatus(data:UpdateStatusValidator,db:AsyncSession=Depends(get_db)):
    try:
        print(data)
        return await control.updatestatuscontrol(data,db)
    except Exception as e:
        print("Error in updatestatus router")
        raise
@router.get("/userbookings")
async def userbooking(id:int = Depends(get_token_user_id),Adb:AsyncSession=Depends(get_db)):
    try:
       # print(data)
        return await control.getuserbooking(id,Adb)
    except Exception as e:
        print("Error in updatestatus router")
        raise

@router.post("/book/bulk")
async def bookslot(data:list[addslot],db:AsyncSession=Depends(get_db)):
    try:
        print("Inside bulk booking")
        return await control.bookbulkslot(data,db)
    except Exception as e:
            raise