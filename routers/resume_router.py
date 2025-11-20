# main.py
from fastapi import APIRouter, HTTPException, UploadFile, File, Request
import os
from util.resume_parser import parse_resume
from tasks.celery_app import celery_app

from slowapi import Limiter
from slowapi.util import get_remote_address


resume_router = APIRouter(prefix="/resume", tags=["Resume Parser"])
limiter = Limiter(key_func=get_remote_address)

@resume_router.post("/parse_async")
@limiter.limit("5/minute")
async def parse_resume_async(request: Request, file: UploadFile = File(...)):
    allowed_ext = [".pdf", ".docx"]
    filename = file.filename
    ext = os.path.splitext(filename)[1]

    if ext not in allowed_ext:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX allowed!")

    save_path = f"uploads/{filename}"

    os.makedirs("uploads", exist_ok=True)

    # Save uploaded file
    with open(save_path, "wb") as f:
        f.write(await file.read())

    # Send task to Celery
    # task = celery_parse_resume.delay(save_path, ext)

    # Without Celery
    try:
        parsed_data = parse_resume(save_path, ext)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "message": "Resume parsing success",
        "data": parsed_data
        # "task_id": task.id
    }


@resume_router.get("/task_status/{task_id}")
@limiter.limit("10/minute")
def get_task_status(request: Request, task_id: str):
    result = celery_app.AsyncResult(task_id)

    return {
        "task_id": task_id,
        "status": result.status,
        "result": result.result
    }

