from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from turfbooking.schemas.user import userResponse,loginUser,createUser,updateUser
from turfbooking.controller.user_controller import UserController
from turfbooking.dependency.getdb import get_db
from turfbooking.exceptions.UserAlreadyExistsError import UserAlreadyExistsError
from fastapi import HTTPException
from turfbooking.service.jwtdependency import get_token_user_id
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.dependency.async_getdb import get_db as async_db_get


router = APIRouter(prefix ="/user",tags=["User"])
control = UserController()
from pydantic import BaseModel
class failure(BaseModel):
    msg:str
    reason:str

class APIResponse(BaseModel):
    success: bool
    data: userResponse|failure

@router.post("/",response_model=APIResponse)
def create_user(user:createUser,db:Session = Depends(get_db)):
    try:
        return control.create_user(user, db)
    except UserAlreadyExistsError as e:
        raise HTTPException(
            status_code=409,
            detail={
                "success": False,
                "message": "User Already Exists"  
            }
        )

@router.get("/get",response_model=APIResponse)
def show(id:int = Depends(get_token_user_id),db:Session = Depends(get_db)):
    try:
        print("inside show router")
        return control.getUser(id,db)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
@router.put("/",response_model=APIResponse)
def updateUser(user:updateUser,id:int = Depends(get_token_user_id),db:Session = Depends(get_db)):
    try:
        return control.updateUser(id,user,db)
    except Exception as e :
        print(e)
        raise HTTPException(status_code=400,detail ="Failed to Update user")
        
@router.delete("/delete",response_model=APIResponse)
def deleteUser(id:int = Depends(get_token_user_id),db:Session=Depends(get_db)):
    try:
        return control.deleteUser(id,db)
    except Exception as e:
        print("error :",e)
        raise

@router.post("/login")
async def loginUser(data:loginUser,db:Session = Depends(async_db_get)):
    try:
        return await control.userlogin(data,db)
    except Exception as e:
        print("Error in loginUser function")
        raise
