from jose import jwt, JWTError
from jose.exceptions import ExpiredSignatureError
from fastapi import HTTPException, status
from datetime import datetime, timedelta
from turfbooking.schemas.user import payload
from turfbooking.config import Jwt_secret,Jwt_expire,algorithm

def createtoken(user_id: int, is_admin: bool) -> str:
    expire_time = datetime.utcnow() + timedelta(minutes=int(Jwt_expire))

    payload = {
        "id": str(user_id),     
        "is_admin": is_admin,    
        "exp": expire_time
    }
    token = jwt.encode(payload, Jwt_secret, algorithm)
    return token

def decodejWT(token:str) -> payload | None:
    try:
        payload = jwt.decode(token,Jwt_secret,algorithms=[algorithm])
        print(payload)
        return payload
    except ExpiredSignatureError:
        raise HTTPException(
            status_code=400,
            detail="Token has expired"
        )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
def verifyJWT(token:str) -> payload|None:
    try:
        payload = decodejWT(token)
        return payload
    except jwt.ExpiredSignatureError:
        print("Jwt expired")
        raise
    except jwt.JWTError:
        print("Jwt Error")
        raise


