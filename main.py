
from fastapi import FastAPI, Depends, HTTPException, Path
from pydantic import BaseModel, Field
import models
from models import Users  # Explicit import
from typing import Annotated
from sqlalchemy.orm import Session
from starlette import status
from database import engine, SessionLocal
from api import auth


app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

#class UserRequest(BaseModel):

    #username: str = Field(min_length=3)
    #full_name: str = Field(min_length=3, max_length=100)
    #password: str = Field(min_length=6)
