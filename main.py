
from fastapi import FastAPI, Depends, HTTPException, Path
from pydantic import BaseModel, Field
import models
from models import User  # Explicit import
from typing import Annotated
from sqlalchemy.orm import Session
from starlette import status
from database.db_manager import engine, SessionLocal
from api import auth, documents


app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(documents.router)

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
