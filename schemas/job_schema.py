# job_schemas.py
from pydantic import BaseModel
from typing import Optional

# create job
class JobCreateSchema(BaseModel):
    title: str
    description: str
    department: Optional[str] = None
    location: Optional[str] = None
    employment_type: Optional[str] = "Full-time"
    experience_required: Optional[int] = 0

# Update job
class JobUpdateSchema(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    department: Optional[str] = None
    location: Optional[str] = None
    employment_type: Optional[str] = None
    experience_required: Optional[int] = None