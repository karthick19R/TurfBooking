from turfbooking.schemas.admin_Schema import CreateAdminSchema,ResultCreateAdmin
from turfbooking.models.admin import Admin
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from turfbooking.models.user import User
from sqlalchemy import select
from fastapi import HTTPException
from asyncpg.exceptions import UniqueViolationError
from turfbooking.schemas.user import loginUser


class AdminRepository:
    async def createAdmin(self,admin:CreateAdminSchema,db : AsyncSession):
        try:
            # admin = Admin(**data.model_dump())
            db.add(admin)
            await  db.commit()
            await db.refresh(admin)
            return admin
        except IntegrityError as e:
            await db.rollback()
            constraint = getattr(e.orig, "constraint_name", None)
            if constraint == "admins_phone_number_key":
                msg = "Phone number already exists"
            elif constraint == "admins_email_key":
                msg = "Email already exists"
            else:
                msg = "Duplicate value"
            raise HTTPException(status_code=409, detail={"success":False,"data":msg})
        except Exception as e:
            await db.rollback()
            raise
    async def getalluser(self, db: AsyncSession):
        result = await db.execute(select(User))
        users = result.scalars().all()
        return users
    async def adminlogin(self,data:loginUser,db:AsyncSession):
        try:
            admin = await db.execute(select(Admin).where(Admin.email == data.email))
            return admin.scalar_one_or_none()
        except Exception as e:
            print("Error in User login repository")
            raise 
    async def getadmin(self,id:int,db:AsyncSession):
        try:
            print("inside show repo")
            admin = await db.execute(select(Admin).where(Admin.id == id))
            print(admin)
            user =admin.scalar_one_or_none()
            print(user)
            return user
        except Exception as e:
            raise
