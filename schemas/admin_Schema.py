from pydantic import BaseModel, EmailStr, Field

class CreateAdminSchema(BaseModel):
    name: str = Field(..., min_length=2, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=8)
    phone_number: str = Field(
        ...,
        min_length=10,
        max_length=15,
        pattern=r'^\+?[0-9]+$'
    )
class ResultCreateAdmin(BaseModel):
    id:int
    name: str = Field(..., min_length=2, max_length=20)
    email: EmailStr 
    phone_number: str = Field(
        ...,
        min_length=10,
        max_length=15,
        pattern=r'^\+?[0-9]+$'
    )
class ResponseAdmin(BaseModel):
    success : bool
    data: ResultCreateAdmin | None