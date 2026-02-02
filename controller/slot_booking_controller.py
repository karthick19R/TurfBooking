from turfbooking.repositories.turf_booking_repository import TurfSlotRepository
from turfbooking.domains.slot_booking_domain import TurfSlotDomain
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from turfbooking.schemas.slot import addslot,bookresult,slotResult,UpdateStatusValidator


class TurfSlotBooking:
    def __init__(self):
        self.slotRepo = TurfSlotRepository()
        self.slotDomain = TurfSlotDomain()
    async def checkavaiable(self,id:int , time :datetime ,db :AsyncSession):
        try:
            result = await self.slotRepo.checkavaiable(id,time,db)
            result = self.slotDomain.checkavaiable(result)
            if  result :
                return {
                    "success" : True,
                    "data":"Slot is available"
                }
            return {
                    "success" : False,
                    "data":"Slot is not available"
                }
            
        
        except HTTPException as e:
            print("HTTPException in checkavailable")
            raise
        except Exception as e:
            print("Exception in checkavailable",e)
            raise
    async def bookslot(self,data:addslot,db:AsyncSession) -> slotResult :
        try:
            result = await self.slotRepo.bookslot(data,db)
            result = self.slotDomain.bookslot(result)
            return {
                "success" : True,
                "data":result
            }
        except:
            print("Error in Bookslot")
            raise
    async def getallbookedslots(self,db:AsyncSession):
        try:
            result = await self.slotRepo.get_all_booked_slots(db)
            result = self.slotDomain.get_all_booked_slots(result)
            return {
                "success" : True,
                "data":result
            }
        except Exception as e:
            print("Error in getallbookedslots",e)
            raise
    async def updatestatuscontrol(self,data:UpdateStatusValidator,db:AsyncSession):
        try:
            print(data)
            result=await self.slotRepo.updatestatus(data,db)
            result =  self.slotDomain.updatestatus(result)
            return {
                "success":True,
                "data":result
            }
        except Exception as e:
            print("Error in updatestatus controller")
            raise
    async def getuserbooking(self,id:int,Adb:AsyncSession):
        try:
            result = await self.slotRepo.getuserbooings(id,Adb)
            #result = self.slotDomain.get_all_booked_slots(result)
            return {
                "success" : True,
                "data":result
            }
        except Exception as e:
            print("Error in getallbookedslots",e)
            raise
    async def bookbulkslot(self,data:list[addslot],db:AsyncSession):
        try:
            result = await self.slotRepo.bookbulkslot(data,db)
            result = self.slotDomain.bookbulkslot(result)
            return {
                "success" : True,
                "data" : result
            }
        except :
            raise
