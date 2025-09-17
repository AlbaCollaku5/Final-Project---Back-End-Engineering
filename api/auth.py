from datetime import datetime, timedelta, timezone
from typing import Optional
from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, Field
from models import Users
#from passlib.context import CryptContext
#from jose import jwt, JWTError
#from database import init_db, get_user, create_user

router = APIRouter()

class CreateUserRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: str
    first_name: str 
    last_name: str
    hashed_password: str = Field(..., min_length=6)
    role: str

@router.post("/auth/", status_code=201, response_model=CreateUserRequest)
def create_user(create_user_request: CreateUserRequest):
    create_user_models = Users(
        email = create_user_request.email,
        username = create_user_request.username,
        first_name = create_user_request.first_name,
        last_name = create_user_request.last_name,
        role = create_user_request.role,
        hashed_password = create_user_request.hashed_password,
        is_active = True
    )
    return create_user_models
