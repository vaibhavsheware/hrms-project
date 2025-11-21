# core/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    def __init__(self):
        # JWT configs
        self.SECRET_KEY = os.getenv("SECRET_KEY")
        self.ALGORITHM = os.getenv("ALGORITHM")
        self.ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

        # RESET configs
        self.RESET_SECRET_KEY = os.getenv("RESET_SECRET_KEY")
        self.RESET_EXPIRE_MINUTES = int(os.getenv("RESET_EXPIRE_MINUTES", 10))

        # Password hash configs
        self.HASH_TECH = os.getenv("PASS_TECH", "argon2")


settings = Settings()
