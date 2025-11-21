# jwt_util.py
from jose import jwt, JWTError
from datetime import datetime, timedelta
from fastapi import HTTPException
from core.config import settings

def create_jwt_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes= settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    return jwt.encode(to_encode,settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    

def create_reset_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=settings.RESET_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm= settings.ALGORITHM)

    return token


def verify_reset_token(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms= [settings.ALGORITHM])
        return payload
    
    except JWTError as e:
        raise HTTPException(status_code=401, detail=f"Something is wrong, Invalid or expired token: {e}")