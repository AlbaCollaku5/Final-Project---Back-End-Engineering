from sqlmodel import ForeignKey
from database import Base 
from sqlalchemy import Column, DateTime, Integer, String, Boolean, func


#what kind of db table we will create in the future// the actual records in the table 
class Users(Base):
    __tablename__ = 'users'

    user_id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)


class Document(Base):
    __tablename__ = 'documents'

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    owner_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    file_type = Column(String)