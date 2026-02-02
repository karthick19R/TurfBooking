from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.controller.turf_controller import TurfController
from turfbooking.dependency.async_getdb import get_db
from turfbooking.schemas.turf import createTurf,updateTurf,TurfResponse
from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/turf",tags=["turf"])
control = TurfController()
from pydantic import BaseModel

class failure(BaseModel):
    msg:str
    reason:str

class APIResponseall(BaseModel):
    success: bool
    data: list[TurfResponse]|failure

class APIResponse(BaseModel):
    success: bool
    data: TurfResponse|failure
@router.get("/getall",response_model=APIResponseall)
async def getall(db:AsyncSession = Depends(get_db)):
    try:
        return await control.getall(db)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail={
                    "success": False,
                    "message": str(e)
                }
        )

@router.get("/get/{id}",response_model=APIResponse)
async def getall(id:int,db:AsyncSession = Depends(get_db)):
    try:
        return await control.getturf(id,db)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail={
                    "success": False,
                    "message": str(e)
                }
        )

@router.post("/",response_model=APIResponse)
async def createTurf(data:createTurf,db:AsyncSession=Depends(get_db)):
    try:
        return await control.addturf(data,db)
    except IntegrityError as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": "Turf with this turf number already exists"
                })
    except Exception as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": str(e)
                })

@router.put("/{id}",response_model=APIResponse)
async def updateTurfStatus(id:int,data:updateTurf,db:AsyncSession=Depends(get_db)):
    try:
        return await control.updateTurfStatus(id,data,db)
    except IntegrityError as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": "Cannot update turf status ,try again"
                })
    except Exception as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": str(e)
                })
@router.delete("/{id}",response_model=APIResponse)
async def deleteTurf(id:int,db:AsyncSession = Depends(get_db)):
    try:
        return await control.deleteTurf(id,db)
    except HTTPException as e:
        raise
    except IntegrityError as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": "Cannot update turf status ,try again"
                })
    except Exception as e:
        raise HTTPException(status_code =400,detail={
                    "success": False,
                    "message": str(e)
                })