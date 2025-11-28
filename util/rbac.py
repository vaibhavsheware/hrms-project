from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from sqlalchemy.orm import Session

from auth.jwt_util import verify_token
from database.database import get_db
from database.models import User, Blacklisted_token

auth_scheme = HTTPBearer()


# Get Current User
# This is for JWT to let only users can access the endpoints
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(auth_scheme), db: Session = Depends(get_db)):
    try:
        token = credentials.credentials
        payload = verify_token(token)
        username = payload.get("sub")

        bl_token = db.query(Blacklisted_token).filter(Blacklisted_token.token == token).first()
        if bl_token:
            raise HTTPException(status_code=400, detail= "Already Logged Out User!!")

        if not username:
            raise HTTPException(status_code=400, detail= "Invalid token")
        
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise HTTPException(status_code=400, detail= "Invalid User")
        
        return user
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error in get_current_user: {e}")
        raise HTTPException(status_code=500, detail="Database connection error") from e

# Role based Access Control
# This is RBAC which allows only authorized user must access endpoints
def require_role(*role: str):
    def wrapper(current_user: User = Depends(get_current_user)):
        # check the user's role is one of the allowed roles
        if current_user.role not in role:
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return current_user
    return wrapper