# jobs_router.py
from fastapi import Depends, APIRouter, HTTPException, Request
from sqlalchemy.orm import Session

from database.database import get_db
from database.models import Job, User
from schemas.job_schema import JobCreateSchema, JobUpdateSchema
from util.rbac import require_role, get_current_user

from slowapi import Limiter
from slowapi.util import get_remote_address


router = APIRouter(prefix="/jobs", tags=["Jobs"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/")
@limiter.limit("5/minute")
def create_job(
    request: Request,
    job_data: JobCreateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    new_job = Job(
        title=job_data.title,
        description=job_data.description,
        department=job_data.department,
        location=job_data.location,
        employment_type=job_data.employment_type,
        experience_required=job_data.experience_required
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job

# model_dump(exclude_unset=True): Pydantic model of JobUpdateSchema excluding the unset attributes
@router.put("/{job_id}", dependencies=[Depends(require_role("admin", "hr"))])
@limiter.limit("5/minute")
def update_job(request: Request,job_id:int, job_data: JobUpdateSchema, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    for key, value in job_data.model_dump(exclude_unset=True).items():
        setattr(job ,key, value)

    db.commit()
    db.refresh(job)

    return job

@router.get("/")
@limiter.limit("10/minute")
def all_jobs(request: Request,page: int = 1, limit: int = 5,db: Session = Depends(get_db)):
    skip = (page - 1)*limit

    jobs = db.query(Job).offset(skip).limit(limit).all()

    return jobs

@router.get("/{job_id}")
@limiter.limit("10/minute")
def get_job_by_id(request: Request,job_id: int, db: Session= Depends(get_db)):
    job  = db.query(Job).filter(Job.id == job_id).first()

    return job

@router.delete("/{job_id}", dependencies=[Depends(require_role("admin"))])
@limiter.limit("5/minute")
def delete_job_by_id(request: Request, job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(status_code= 400, detail="Job not found")

    db.delete(job)
    db.commit()

    return {"message": f"JobID {job_id} deleted"}


@router.get("/deactivate_job/{job_id}")
def deactivate_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    # print("1",job.is_active)
    if not job:
        raise HTTPException(status_code=400, detail="Job not found")
    
    if not job.is_active:
        raise HTTPException(status_code=400, detail="Job is already deactivated!")
    
    job.is_active = False
    # print("2",job.is_active)
    db.commit()
    db.refresh(job)

    return {"Message": "Job Deactivated",
            "Detail": job}
    
