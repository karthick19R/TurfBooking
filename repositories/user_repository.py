from sqlalchemy.orm import Session
from turfbooking.models.user import User
from sqlalchemy.exc import IntegrityError
from turfbooking.exceptions.UserAlreadyExistsError import UserAlreadyExistsError
from turfbooking.schemas.user import updateUser,loginUser
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

class UserRepository:
    def create_user(self,user:User,db:Session):
        try:
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError as e:
            print("user_repo problem")
            db.rollback()
            raise UserAlreadyExistsError(original_error = e)
    def getUser(self,id:int,db:Session):
        try:
            print("inside show repo")
            user = db.get(User,id)
            print(user)
            return user
        except Exception as e:
            raise
    def updateUser(self, id: int, data: updateUser, db: Session):
        try:
            print("update user")
            user = db.get(User, id)
            if not user:
                raise UserNotFoundError(f"User with id {id} not found")
            print("user found :",user)
            update_data = data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                if key == "password":
                    value = hash_password(value)  
                setattr(user, key, value)
            db.commit()
            db.refresh(user)
            return user

        except IntegrityError as e:
            print("error in updateuser")
            db.rollback()
            raise UserAlreadyExistsError(original_error=e)
    def deleteUser(self, id: int, db: Session):
        try:
            user = db.get(User, id)
            if not user:
                raise Exception(f"User with id {id} not found")
            db.delete(user)
            print(db.commit())
            return user
        except Exception as e:
            raise HTTPException(
                status_code=404,
                detail="User not found")
    async def userlogin(self,data:loginUser,db:AsyncSession):
        try:
            user = await db.execute(select(User).where(User.email == data.email))
            return user.scalar_one_or_none()
        except Exception as e:
            print("Error in User login repository")
            raise 

