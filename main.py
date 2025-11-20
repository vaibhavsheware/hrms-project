# main.py
from fastapi import FastAPI

from database.database import engine
from database.models import Base

from routers.jobs_router import router
from routers.users_router import user_route
from routers.resume_router import resume_router
from routers.root import root_router


from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware


app = FastAPI(
    title="HRMS Job Portal API",
    description="Backend API for Job Portal with Auth, Resume Parsing, RBAC, Celery",
    version="1.0.0"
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
