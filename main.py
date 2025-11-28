# main.py
from fastapi import FastAPI

from routers.jobs_router import router
from routers.users_router import user_route
from routers.resume_router import resume_router
from routers.root import root_router

from database.database import engine, Base
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="HRMS Job Portal API",
    description="Backend API for Job Portal with Auth, Resume Parsing, RBAC, Celery",
    version="1.0.0"
)

# Create all tables on app startup
@app.on_event("startup")
def startup_event():
    """Initialize database tables and cleanup connections on startup."""
    engine.dispose()
    Base.metadata.create_all(bind=engine)
    print("✓ Database initialized on startup.")

# Allow origins
origins = [
    "http://localhost:3000",   # React local
    "http://127.0.0.1:3000",
    "http://localhost:5173",   # Vite frontend
    "*",                       # Allow all (not recommended in production)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Set Rate Limiter
limiter = Limiter(key_func= get_remote_address)
app.state.limiter = limiter

# Exception Handler
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Middleware
app.add_middleware(SlowAPIMiddleware)


app.include_router(root_router)
app.include_router(user_route)
app.include_router(router)
app.include_router(resume_router)
