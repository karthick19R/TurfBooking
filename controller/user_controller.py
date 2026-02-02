from turfbooking.models.user import User
from turfbooking.schemas.user import createUser,loginUser,userResponse,updateUser
from turfbooking.repositories.user_repository import UserRepository
from turfbooking.domains.user_domain import UserDomain
from turfbooking.service.password import passwordhash
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.exceptions.UserAlreadyExistsError import UserAlreadyExistsError
class UserController:
    def __init__(self):
        self.userRepo = UserRepository()
        self.userDomain = UserDomain()

    def create_user(self,data:createUser,db:Session):
        try:
            hashpass = passwordhash(data.password)
            # print(data)
            user =User(name = data.name,email = data.email,phone_number=data.phone_number,password=hashpass)
            result = self.userRepo.create_user(user,db)
            result = self.userDomain.to_create_user_response(result)
            return {
                "success" : True,
                "data" : result
            }
        except UserAlreadyExistsError as e:
            raise 
    def getUser(self,id:int,db:Session):
        try:
            print("inside show contoller")
            result = self.userRepo.getUser(id,db)
            result = self.userDomain.to_user_response(result)
            return {"success" :True,"data":result}
        except Exception as e:
            raise
    def updateUser(self,id:int,data:updateUser,db:Session):
        try:
            print("put controller before repo")
            result = self.userRepo.updateUser(id,data,db)
            print("put controller before domain")
            result = self.userDomain.to_user_response(result)
            return {
                "success":True,
                "data":result
            }
        except Exception as e:
            print(e)
            raise
        except UserAlreadyExistsError as e:
            raise
    def deleteUser(self,id:int,db:Session):
        try:
            result = self.userRepo.deleteUser(id,db)
            result = self.userDomain.deleteUser(result)
            return{
                "success":True,
                "data":result
                }
        except Exception as e:
            print("Exception: ",e)
            raise

    async def userlogin(self,data:loginUser,db:AsyncSession):
        try:
            result = await self.userRepo.userlogin(data,db)
            token = self.userDomain.userlogin(result,data)
            return {
                "success": True,
                "data":token
            }
        except Exception as e:
            print("Error in Userlogin controller")
            raise
