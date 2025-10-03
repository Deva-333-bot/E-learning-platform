from fastapi import FastAPI

from app.routers import auth, courses

app = FastAPI(title="E-Learning API")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])
