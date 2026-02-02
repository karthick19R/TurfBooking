from turfbooking.schemas.admin_Schema import ResultCreateAdmin,ResponseAdmin
from turfbooking.models.admin import Admin
from turfbooking.schemas.user import loginUser
from turfbooking.service.password import verifypassword
from turfbooking.service.jwt import createtoken
class AdminDomain:
    def createAdmin(self,data:Admin):
        print(data)
        return data
    def getalluser(selff,data):
        return data
    def adminlogin(self,user:Admin,data:loginUser):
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
            is_admin=True
        )
        print(token)
        return token
    def adminshow(self,data:Admin):
        return data