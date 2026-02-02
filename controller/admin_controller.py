from turfbooking.repositories.admin_repository import AdminRepository
from turfbooking.domains.admin_domain import AdminDomain
from turfbooking.schemas.admin_Schema import CreateAdminSchema,ResultCreateAdmin,ResponseAdmin
from sqlalchemy.ext.asyncio import AsyncSession
from turfbooking.schemas.user import loginUser
from turfbooking.models.admin import Admin
from turfbooking.service.password import passwordhash


class AdminController:
    def __init__(self):
        self.adminRepo=AdminRepository()
        self.adminDomain = AdminDomain()
    async def createAdmin(self,data:CreateAdminSchema,db:AsyncSession)->ResponseAdmin:
        try:
            hashpass = passwordhash(data.password)
            print(hashpass)
            admin =Admin(name = data.name,email = data.email,phone_number=data.phone_number,password=hashpass)
            result = await self.adminRepo.createAdmin(admin,db)
            print("before domain ",result)
            result= self.adminDomain.createAdmin(result)
            return  {
                "success" :True,
                "data":result
            }
        except:
            print("Error in Create Admin")
            raise
    async def getalluser(self,db:AsyncSession):
        try:
            result = await self.adminRepo.getalluser(db)
            # print("before domain ",result)
            result= self.adminDomain.getalluser(result)
            return  {
                "success" :True,
                "data":result
            }
        except Exception as e:
            raise
    async def adminlogin(self,data:loginUser,db:AsyncSession):
        try:
            result = await self.adminRepo.adminlogin(data,db)
            token = self.adminDomain.adminlogin(result,data)
            return {
                "success": True,
                "data":token
            }
        except Exception as e:
            print("Error in Userlogin controller")
            raise
    async def getadmin(self,id:int,db:AsyncSession):
        try:
            print("inside show contoller")
            result = await self.adminRepo.getadmin(id,db)
            print(result)
            result = self.adminDomain.adminshow(result)
            return {"success" :True,"data":result}
        except Exception as e:
            raise
    