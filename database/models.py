# models.py
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime
from database.database import engine

Base = declarative_base()

Base.metadata.create_all(bind=engine)

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    department = Column(String(100))
    location = Column(String(100))
    employment_type = Column(String(50))
    experience_required = Column(Integer)
    created_at = Column(DateTime, default=datetime.now())
    is_active = Column(Boolean, default=True)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index= True)
    username = Column(String, unique=True, index=True)
    password = Column(String(200))
    role = Column(String(50), default = "employee", nullable=False)

class Blacklisted_token(Base):
    __tablename__ = "blacklisted_tokens"

    id = Column(Integer, primary_key=True)
    token = Column(String(100), nullable = False)
    blacklisted_at= Column(DateTime, default= datetime.now()) 