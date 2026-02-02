from datetime import datetime
from pydantic import BaseModel
from typing import Literal
from turfbooking.schemas.user import userResponse
from turfbooking.schemas.turf import createTurf
class addslot(BaseModel):
    user_id:int
    turf_id:int
    price:float
    slot_time:datetime

class BookingData(BaseModel):
    id: int
    turf_id: int
    user_id: int
    slot_time: datetime
    price: float
    status: str
    created_at: datetime
class bookresult(BaseModel):
    success:bool
    data :BookingData
    

class slotResult(BaseModel):
    success : bool
    data : bookresult
class SlotOut(BaseModel):
    id: int
    slot_time: datetime
    price: float
    status: str
    created_at: datetime
    turf: createTurf
    user: userResponse 

    class Config:
        from_attributes = True
class SlotListResponse(BaseModel):
    success: bool
    data: list[SlotOut]

    class Config:
        from_attributes = True

class UpdateStatusValidator(BaseModel):
    id:int
    status : Literal["completed","cancelled"]

class availablevalidate(BaseModel):
    success:bool
    data:str