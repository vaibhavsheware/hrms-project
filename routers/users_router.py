# user_router.py
from fastapi import Depends, APIRouter, HTTPException, Request
from sqlalchemy.orm import Session
from database.database import engine, get_db
from database.models import  User, Blacklisted_token
from schemas.user_schema import  UserCreate, UserLogin, UserResponse
from auth.password_util import hash_password, verify_password
from auth.jwt_util import create_jwt_token, verify_token, create_reset_token, verify_reset_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from slowapi import Limiter
from slowapi.util import get_remote_address

auth_scheme = HTTPBearer()

user_route = APIRouter(prefix = "/user", tags=["Users"])

# Set Rate Limiter
limiter = Limiter(key_func= get_remote_address)

# @user_route.post("/create", response_model= UserResponse)
@user_route.post("/create")
@limiter.limit("2/minute")
def create_user(request: Request, user: UserCreate, db: Session = Depends(get_db)):

    existing= db.query(User).filter(User.username == user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="User Already Exists!!")

    hased_password= hash_password(user.password)
    new_user = User(username = user.username, password= hased_password, role = user.role)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# @user_route.get("/", response_model= List[UserResponse])
@user_route.get("/")
@limiter.limit("2/minute")
def get_all_user(request: Request, db: Session = Depends(get_db)):
    user = db.query(User).all()

    return user

@user_route.get("/id/{user_id}", response_model= UserResponse)
def get_user_by_id(request: Request, user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="User Do Not Exist")

    return user


@user_route.delete("/id/{user_id}")
@limiter.limit("2/minute")
def delete_user_by_id(request: Request, user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail= "User Not found")
    db.delete(user)
    db.commit()
    return {"msg": f"User id: {user_id} deleted"}


@user_route.post("/login")
@limiter.limit("2/minute")
def login(request: Request, user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_data.username).first()

    if not user:
        return {"message": "No user found!!"}
    
    check_password= verify_password(user_data.password, user.password)
    if not check_password:
        raise HTTPException(status_code=401, detail="Invalid password")
    
    token = create_jwt_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}


@user_route.get("/login_check")
def login_check(request: Request, credentials: HTTPAuthorizationCredentials = Depends(auth_scheme), db: Session = Depends(get_db)):
    token = credentials.credentials
    payload = verify_token(token)
    username = payload.get("sub")
    if username is None:
        raise HTTPException(status_code=400, detail="Invalid Token")
    
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found!!")
    return {"username": user.username}

@user_route.get("/debug-token")
def debug_token(credentials: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    return {"token": credentials.credentials}


@user_route.post("/forgot_password")
@limiter.limit("2/minute")
def forgot_password(request: Request, username: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()

    if not user:
        raise HTTPException(status_code=400, detail="No user found!!")
    
    reset_token = create_reset_token({"sub": username, "purpose": "reset"})
    reset_link = f"http://localhost:8000/reset-password?token={reset_token}"

    return {"Message": "Reset Password Link generated", "Link": reset_link}
    
@user_route.post("/reset-password")
@limiter.limit("2/minute")
def reset_password(request: Request, token: str, new_password:str, db: Session = Depends(get_db)):
    payload = verify_reset_token(token)
    if not payload and payload.get("purpose") != 'reset':
        raise HTTPException(status_code=400, detail="Invalid token, Not for Reset!!")
    
    username= payload.get("sub")
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found!!") 

    user.password = hash_password(new_password)
    db.commit()
    db.refresh(user)

    return {"message": "Password updated successfully!"}

@user_route.get("/logout")
@limiter.limit("5/minute")
def logout(request: Request, credential: HTTPAuthorizationCredentials =Depends(auth_scheme), db: Session = Depends(get_db)):

    token = credential.credentials
    
    existing = db.query(Blacklisted_token).filter(Blacklisted_token.token == token).first()
    if existing:
        return {"message": "Already logged out"}

    bl_token = Blacklisted_token(token= token)

    db.add(bl_token)
    db.commit()
    db.refresh(bl_token)

    return {"Messase": "Logout Successfull"}
