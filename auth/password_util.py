# utils.py

from passlib.context import CryptContext
from core.config import settings 

pwd_context = CryptContext(schemes=[settings.HASH_TECH],deprecated = "auto")

def hash_password(password: str) -> str:
    if not isinstance(password, str):
        raise ValueError("Password must be a string")
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
