# tasks.py
from tasks.celery_app import celery_app
from util.resume_parser import parse_resume
import time

@celery_app.task
def celery_parse_resume(file_path: str, ext: str):
    time.sleep(5)
    parsed = parse_resume(file_path, ext)
    return parsed
