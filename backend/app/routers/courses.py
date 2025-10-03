from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_courses():
    return [{"id": 1, "title": "Intro to React"}, {"id": 2, "title": "FastAPI Basics"}]
