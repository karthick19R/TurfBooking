from fastapi.security import OAuth2PasswordBearer
from turfbooking.service.jwt import verifyJWT
from fastapi import Depends
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/login")

def get_token_user_id(token:str = Depends(oauth2_scheme))->int:
    payload = verifyJWT(token)
    if  payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
    id= payload.get("id")
    if id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )
    return int(id)

def checkadmin(token:str = Depends(oauth2_scheme))->bool:
    payload = verifyJWT(token)
    if  payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
    isadmin= payload.get("is_admin")
    if isadmin is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )
    return isadmin


