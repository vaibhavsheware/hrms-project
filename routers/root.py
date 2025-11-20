from fastapi import APIRouter

root_router = APIRouter()

@root_router.get("/")
def read_root():
    '''Welcome to the Job Portal API, use http://127.0.0.1:8000/docs for API documentation'''
    return {"message": "Welcome to the Job Portal API, use http://127.0.0.1:8000/docs for API documentation"}
