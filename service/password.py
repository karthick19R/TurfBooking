from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def passwordhash(old:str):
    return pwd_context.hash(old)

def verifypassword(user_password:str,original_password:str) -> bool:
    return pwd_context.verify(user_password,original_password)