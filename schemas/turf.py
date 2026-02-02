from pydantic import BaseModel

class createTurf(BaseModel):
    name: str
    location:str
    turf_number: str
    is_open:bool

class updateTurf(BaseModel):
    is_open:bool

class TurfResponse(BaseModel):
    id: int
    name: str
    location: str
    turf_number: str
    is_open: bool

    class Config:
        from_attributes = True
