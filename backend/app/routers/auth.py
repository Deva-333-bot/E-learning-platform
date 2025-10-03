from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class UserRegister(BaseModel):
    name: str
    email: str
    password: str
    role: Optional[str] = "student"

@router.post("/register")
def register(user: UserRegister):
    return {"msg": "User registered", "user": user}

@router.post("/login")
def login(email: str, password: str):
    return {"msg": "User logged in", "email": email}
