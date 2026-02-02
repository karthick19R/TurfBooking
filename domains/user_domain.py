from turfbooking.schemas.user import createUser, userResponse,loginUser
from turfbooking.models.user import User
from turfbooking.service.password import verifypassword
from turfbooking.service.jwt import createtoken
from fastapi import HTTPException
class UserDomain:

    def to_user_response(self, user: User) -> userResponse:
        return userResponse(
            id=user.id,
            name=user.name,
            phone_number=user.phone_number,
            email=user.email,
        )

    def to_create_user_response(self, user: User):
        return userResponse(
            id=user.id,
            name=user.name,
            phone_number=user.phone_number,
            email=user.email,
        )
    def deleteUser(self,user :User | None):
        if user is None:
            return {
                "msg" : "User deleted successfully",
                "reason" : "NO data Found"
            }
        else:
            return {
                "msg":"User not deleted properly",
            }
    def userlogin(self,user:User,data:loginUser):
        if not user:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )
        if not verifypassword(data.password,user.password):
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )
        token = createtoken(
            user_id=user.id,
            is_admin=False
        )
        print(token)
        return token