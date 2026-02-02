from turfbooking.repositories.turf_repository import TurfRepository
from turfbooking.domains.turf_domain import TurfDomain
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.schemas.turf import createTurf,updateTurf,TurfResponse
from sqlalchemy.exc import IntegrityError

class TurfController:
    def __init__(self):
        self.turfRepo = TurfRepository()
        self.turfDomain = TurfDomain()

    async def getturf(self,id:int,db:AsyncSession):
        try:
            turf = await self.turfRepo.getturf(id,db)
            turf = self.turfDomain.getturf(turf)
            return {
                "success" : True,
                "data" : turf
            }
        except Exception as e :
            print("Error : ",e)
            raise
    async def getall(self,db:AsyncSession):
        try:
            turfs = await self.turfRepo.getall(db)
            turfs = self.turfDomain.getall(turfs)
            return {
                "success" : True,
                "data" : turfs
            }
        except Exception as e :
            print("Error : ",e)
            raise

    async def addturf(self,data:createTurf,db:AsyncSession):
        try:
            result = await self.turfRepo.addturf(data,db)
            print(result)
            result = self.turfDomain.addturf(result)
            return {
                "success":True,
                "data":result
            }
        except IntegrityError as e:
            raise
        except Exception as e:
            print("Error in addturf")
            print(str(e))
            raise
    async def updateTurfStatus(self,id:int,data:updateTurf,db:AsyncSession):
        try:
            result = await self.turfRepo.updateTurfStatus(id,data,db)
            
            result = self.turfDomain.updateTurfStatus(result)
            return {
                "success":True,
                "data":result
            }
        except IntegrityError as e:
            raise
        except Exception as e:
            print("Error in updateturf")
            print(str(e))
            raise
    async def deleteTurf(self,id:int,db:AsyncSession):
        try:
            result = await self.turfRepo.deleteTurf(id,db)
            print(result)
            result = self.turfDomain.deleteTurf(result)
            return {
                "success":True,
                "data":result
            }
        except IntegrityError as e:
            raise
        except Exception as e:
            print("Error in updateturf")
            print(str(e))
            raise



