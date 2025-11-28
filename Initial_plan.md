AWS key pair:
hrms-aws

app/
├── main.py
├── routers/
│   ├── job_router.py
│   ├── user_router.py
│   └── resume_router.py
├── schemas/
│   ├── job_schema.py
│   ├── user_schema.py
│   └── resume_schema.py
├── database/
│   ├── connection.py
│   └── models.py
├── auth/
│   ├── jwt_util.py
│   └── password_util.py
├── tasks/
│   ├── celery_app.py
│   └── resume_tasks.py
├── utils/
│   ├── resume_parser.py
│   ├── rbac.py
│   └── common.py
└── uploads/

✅ Resume Parsing Module
✅ AI Interview Scheduling
✅ Candidate Application Module
✅ JWT Authentication Flow
✅ Async Job Queue Flow
✅ How Docker + Nginx + EC2 deployment works


📄 6. Job Search & Filters
📃 7. Pagination for Jobs

MiddleWare

Rate Limitting
Add Refresh Tokens
Reverse Proxy
Pagination
Load balancer
Docker + Nginx + EC2 

Build Admin Dashboard APIs
Add Forgot Password + OTP Flow
Add Alembic migrations
Design complete backend for a project (Jobs / Feedback / E-commerce)


# PROJECT: HR Management System (FastAPI)
# Path: README.md
"""
HR Management System - FastAPI backend
Structure, code files, and instructions for a production-ready project.

To run locally (dev):
1. python -m venv .venv && source .venv/bin/activate
2. pip install -r requirements.txt
3. export DATABASE_URL=postgresql+psycopg2://user:pass@localhost/hrms
4. docker-compose up -d  # starts postgres, redis
5. alembic upgrade head  # create tables
6. uvicorn app.main:app --reload

"""

### FILE: docker-compose.yml
"""
version: '3.8'
services:
  api:
    build: .
    command: gunicorn -k uvicorn.workers.UvicornWorker -c docker/gunicorn.conf.py app.main:app
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis
    environment:
      - DATABASE_URL=postgresql+psycopg2://postgres:postgres@postgres/hrms
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/0
  worker:
    build: .
    command: celery -A app.workers.celery_app.celery worker --loglevel=info
    depends_on:
      - redis
      - postgres
  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"
  postgres:
    image: postgres:13
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: hrms
    ports:
      - "5432:5432"
"""

### FILE: Dockerfile
"""
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-c", "docker/gunicorn.conf.py", "app.main:app"]
"""

### FILE: requirements.txt
"""
fastapi[all]==0.100.0
uvicorn==0.22.0
SQLAlchemy==2.0.20
alembic==1.11.1
psycopg2-binary==2.9.7
python-multipart==0.0.6
pydantic==1.10.11
aiofiles==23.1.0
celery==5.3.1
redis==4.5.5
httpx==0.25.0
python-jose==3.3.0
passlib[bcrypt]==1.7.5
pyPDF2==3.0.1
spacy==3.6.0
gunicorn==21.2.0
python-dotenv==1.0.0
boto3==1.28.0
"""

### FILE: app/main.py
"""
from fastapi import FastAPI
from app.routes import job_api, resume_api, interview_api, auth_api
from app.extensions import init_extensions
from app.config import settings

app = FastAPI(title="HRMS FastAPI")

# initialize DB, redis, celery, etc.
init_extensions(app)

app.include_router(auth_api.router, prefix="/api/auth", tags=["auth"])
app.include_router(job_api.router, prefix="/api/jobs", tags=["jobs"])
app.include_router(resume_api.router, prefix="/api/resumes", tags=["resumes"])
app.include_router(interview_api.router, prefix="/api/interviews", tags=["interviews"])

@app.get("/")
def root():
    return {"status": "ok", "service": "HRMS FastAPI"}
"""

### FILE: app/config.py
"""
import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost/hrms")
    CELERY_BROKER_URL: str = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
    CELERY_RESULT_BACKEND: str = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "supersecretkey")
    AWS_S3_BUCKET: str = os.getenv("AWS_S3_BUCKET", "")
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")

settings = Settings()
"""

### FILE: app/extensions.py
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from fastapi import FastAPI
from .config import settings

Base = declarative_base()
engine = create_engine(settings.DATABASE_URL, future=True)
SessionLocal = scoped_session(sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True))

# Celery initialized in workers/celery_app

def init_extensions(app: FastAPI):
    # attach DB session to app.state for easy access
    app.state.db_engine = engine
    app.state.SessionLocal = SessionLocal
    # other initializations (S3 client, etc.) can be added here
    return app
"""

### FILE: app/models/user.py
"""
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.extensions import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    hashed_password = Column(String(256), nullable=False)
    role = Column(String(50), default="recruiter")
    created_at = Column(DateTime, default=datetime.utcnow)
"""

### FILE: app/models/job.py
"""
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from app.extensions import Base

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    skills_required = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
"""

### FILE: app/models/resume.py
"""
from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, DateTime
from datetime import datetime
from app.extensions import Base

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=True)
    candidate_name = Column(String(120))
    email = Column(String(120))
    file_path = Column(String(400))
    parsed_text = Column(Text)
    score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
"""

### FILE: app/models/interview.py
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.extensions import Base

class Interview(Base):
    __tablename__ = "interviews"
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("resumes.id"))
    interview_link = Column(String(400))
    scheduled_at = Column(DateTime)
    status = Column(String(50), default="scheduled")
    created_at = Column(DateTime, default=datetime.utcnow)
"""

### FILE: app/schemas/job_schema.py
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobCreate(BaseModel):
    title: str
    description: Optional[str]
    skills_required: Optional[str]

class JobOut(JobCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
"""

### FILE: app/schemas/resume_schema.py
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ResumeOut(BaseModel):
    id: int
    candidate_name: Optional[str]
    email: Optional[str]
    file_path: Optional[str]
    score: float
    created_at: datetime

    class Config:
        orm_mode = True
"""

### FILE: app/routes/job_api.py
"""
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.job_schema import JobCreate, JobOut
from app.extensions import SessionLocal
from app.models.job import Job

router = APIRouter()

@router.post("/", response_model=JobOut)
def create_job(payload: JobCreate):
    db = SessionLocal()
    job = Job(title=payload.title, description=payload.description, skills_required=payload.skills_required)
    db.add(job)
    db.commit()
    db.refresh(job)
    db.close()
    return job

@router.get("/{job_id}", response_model=JobOut)
def get_job(job_id: int):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    db.close()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
"""

### FILE: app/routes/resume_api.py
"""
from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, HTTPException
from app.extensions import SessionLocal
from app.models.resume import Resume
from app.workers.tasks import parse_resume_task
from app.schemas.resume_schema import ResumeOut

router = APIRouter()

@router.post("/upload", response_model=ResumeOut)
def upload_resume(file: UploadFile = File(...), job_id: int = Form(None), candidate_name: str = Form(None), email: str = Form(None)):
    # Save file locally (for example) - in prod use S3
    contents = file.file.read()
    filename = f"uploads/{file.filename}"
    with open(filename, "wb") as f:
        f.write(contents)

    db = SessionLocal()
    resume = Resume(job_id=job_id, candidate_name=candidate_name, email=email, file_path=filename)
    db.add(resume)
    db.commit()
    db.refresh(resume)
    db.close()

    # enqueue parsing task
    parse_resume_task.delay(resume.id)

    return resume

@router.get("/{resume_id}", response_model=ResumeOut)
def get_resume(resume_id: int):
    db = SessionLocal()
    r = db.query(Resume).filter(Resume.id == resume_id).first()
    db.close()
    if not r:
        raise HTTPException(status_code=404, detail="Resume not found")
    return r
"""

### FILE: app/routes/interview_api.py
"""
from fastapi import APIRouter, HTTPException
from app.extensions import SessionLocal
from app.models.interview import Interview
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/schedule")
def schedule_interview(candidate_id: int):
    db = SessionLocal()
    # naive scheduling: schedule 24 hours from now
    scheduled = datetime.utcnow() + timedelta(days=1)
    link = f"https://meet.example.com/{candidate_id}-{int(scheduled.timestamp())}"
    interview = Interview(candidate_id=candidate_id, interview_link=link, scheduled_at=scheduled)
    db.add(interview)
    db.commit()
    db.refresh(interview)
    db.close()
    return {"message": "Interview scheduled", "link": link}
"""

### FILE: app/routes/auth_api.py
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.extensions import SessionLocal
from app.models.user import User
from passlib.context import CryptContext
from jose import jwt
from app.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter()

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

@router.post("/register")
def register(payload: UserCreate):
    db = SessionLocal()
    hashed = pwd_context.hash(payload.password)
    user = User(username=payload.username, email=payload.email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return {"message": "user created", "id": user.id}

@router.post("/login")
def login(username: str, password: str):
    db = SessionLocal()
    user = db.query(User).filter(User.username == username).first()
    db.close()
    if not user or not pwd_context.verify(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = jwt.encode({"sub": user.username}, settings.SECRET_KEY, algorithm="HS256")
    return {"access_token": token}
"""

### FILE: app/workers/celery_app.py
"""
from celery import Celery
from app.config import settings

celery = Celery("hrms", broker=settings.CELERY_BROKER_URL, backend=settings.CELERY_RESULT_BACKEND)
celery.conf.task_routes = {"app.workers.tasks.*": {"queue": "hrms_queue"}}
"""

### FILE: app/workers/tasks.py
"""
from app.workers.celery_app import celery
from app.extensions import SessionLocal
from app.models.resume import Resume
from app.services.resume_parser import extract_text_from_pdf, clean_text, rank_resume
from app.services.email_service import send_email

@celery.task(bind=True)
def parse_resume_task(self, resume_id: int):
    db = SessionLocal()
    try:
        r = db.query(Resume).filter(Resume.id == resume_id).first()
        if not r:
            return
        text = extract_text_from_pdf(r.file_path)
        cleaned = clean_text(text)
        score = rank_resume(cleaned, "")
        r.parsed_text = cleaned
        r.score = score
        db.add(r)
        db.commit()
        send_email(r.email, "Your resume has been processed")
    finally:
        db.close()
"""

### FILE: app/services/resume_parser.py
"""
import PyPDF2
import re
from typing import Tuple


def extract_text_from_pdf(path: str) -> str:
    try:
        with open(path, "rb") as fh:
            reader = PyPDF2.PdfReader(fh)
            texts = [p.extract_text() or "" for p in reader.pages]
            return "\n".join(texts)
    except Exception:
        return ""


def clean_text(text: str) -> str:
    # basic cleaning; in prod use spaCy pipelines
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def rank_resume(text: str, skills_required: str) -> float:
    # naive scoring: count skill matches
    if not skills_required:
        return 0.0
    skills = [s.strip().lower() for s in skills_required.split(",") if s.strip()]
    score = 0
    for s in skills:
        if s in text.lower():
            score += 1
    return float(score) / max(len(skills), 1) * 100
"""

### FILE: app/services/email_service.py
"""
import boto3
from app.config import settings

# simple wrapper to send email using AWS SES

ses = boto3.client('ses', region_name=settings.AWS_REGION)

def send_email(to_address: str, subject: str, body: str = ""):
    if not to_address:
        return
    try:
        ses.send_email(
            Source=f"no-reply@{settings.AWS_REGION}.example",
            Destination={'ToAddresses': [to_address]},
            Message={
                'Subject': {'Data': subject},
                'Body': {'Text': {'Data': body or subject}}
            }
        )
    except Exception:
        # in prod log the exception
        pass
"""

### FILE: docker/gunicorn.conf.py
"""
bind = '0.0.0.0:8000'
workers = 4
worker_class = 'uvicorn.workers.UvicornWorker'
accesslog = '-'
errorlog = '-'
"""

### FILE: .github/workflows/deploy.yml
"""
name: Deploy HRMS
on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build and push to server
        run: |
          ssh -o StrictHostKeyChecking=no ${{ secrets.EC2_USER }}@${{ secrets.EC2_HOST }} "cd ~/hrms && git pull && docker-compose pull && docker-compose up -d --build"
"""

### FILE: alembic/env.py (minimal)
"""
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from alembic import context
import os
from app.extensions import Base
from app.config import settings

config = context.config
fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline():
    url = settings.DATABASE_URL
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config({
        'sqlalchemy.url': settings.DATABASE_URL
    }, prefix='', future=True)
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
"""

# End of project files

## Single-Company Restriction & Career Page
This HRMS implementation is restricted to a **single company**. All job postings, applications, and admin operations belong to one fixed organization. The system also exposes a **public Career Page API** where applicants can browse open roles and submit applications. Admin APIs remain protected and internal to the company.

