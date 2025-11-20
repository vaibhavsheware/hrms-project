# jwt_util.py
from jose import jwt, JWTError
from datetime import datetime, timedelta
from fastapi import HTTPException


SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_jwt_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    return jwt.encode(to_encode,SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    

RESET_SECRET_KEY = "resetscetkey"
RESET_EXPIRE_MINUTES = 10

def create_reset_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=RESET_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    token = jwt.encode(to_encode, SECRET_KEY, algorithm= ALGORITHM)

    return token


def verify_reset_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms= [ALGORITHM])
        return payload
    
    except JWTError as e:
        raise HTTPException(status_code=401, detail=f"Something is wrong, Invalid or expired token: {e}")