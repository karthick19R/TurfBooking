from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.dependency.async_getdb import get_db
from turfbooking.schemas.user import loginUser,userResponse
from turfbooking.schemas.admin_Schema import ResponseAdmin,ResultCreateAdmin,CreateAdminSchema
from turfbooking.controller.admin_controller import AdminController
from turfbooking.service.jwtdependency import checkadmin
from fastapi import HTTPException
from pydantic import BaseModel
from turfbooking.service.jwtdependency import get_token_user_id

class failure(BaseModel):
    msg:str
    reason:str

class APIResponse(BaseModel):
    success: bool
    data: userResponse|failure

router=APIRouter(prefix="/admin",tags=["admins"])
control = AdminController()
@router.post("/add",response_model=ResponseAdmin)
async def createAdmin(data:CreateAdminSchema,db:AsyncSession =Depends(get_db)):
    try:
        print("Inside Admin creator")
        return await control.createAdmin(data,db)
    except:
        raise 
@router.get("/user/all")
async def getalluser(is_admin : bool = Depends(checkadmin),db:AsyncSession =Depends(get_db)):
    try:
        if not is_admin:
            raise HTTPException(
                status_code=403,
                detail="Invalid token payload"
            )
        print("Inside Admin get all user")
        return await control.getalluser(db)
    except:
        raise 
@router.post("/login")
async def loginUser(data:loginUser,db:AsyncSession = Depends(get_db)):
    try:
        return await control.adminlogin(data,db)
    except Exception as e:
        print("Error in loginUser function")
        raise
@router.get("/",response_model=APIResponse)
async def show(id:int = Depends(get_token_user_id),db:AsyncSession = Depends(get_db)):
    try:
        print("inside show router")
        return await control.getadmin(id,db)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
@router.get("/get/{id}",response_model=APIResponse)
async def showUser(id :int,is_admin : bool = Depends(checkadmin),db:AsyncSession = Depends(get_db)):
    try:
        if not is_admin:
            raise HTTPException(
                status_code=403,
                detail="Unauthorized"
            )
        print("inside show router")
        return await control.getUser(id,db)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )