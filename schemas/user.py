from pydantic import BaseModel,EmailStr

class createUser(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone_number: str


class loginUser(BaseModel):
    email: EmailStr
    password: str

class updateUser(BaseModel):
    email:EmailStr|None=None
    name:str|None=None
    password:str|None=None
class userResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone_number:str

    class Config:
        from_attributes = True
class payload(BaseModel):
    id :int
