import os
import shutil
from pathlib import Path
from sqlalchemy.orm import Session
from models.document import Document
from datetime import datetime
import uuid

STORAGE_DIR = Path("./storage")
STORAGE_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".txt", ".pdf"}

def save_file_to_storage(upload_file) -> str:
    filename = upload_file.filename
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Invalid file extension")

    unique_filename = f"{uuid.uuid4().hex}{ext}"
    destination = STORAGE_DIR / unique_filename
    with destination.open("wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    return unique_filename

def create_document(db: Session, owner_id: int, upload_file) -> Document:
    # Save file physically
    stored_filename = save_file_to_storage(upload_file)
    
    # Save metadata in DB
    new_doc = Document(
        filename=stored_filename,
        original_filename=upload_file.filename,
        owner_id=owner_id,
        uploaded_at=datetime.utcnow()
    )
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc

def get_documents(db: Session, owner_id: int, skip: int = 0, limit: int = 10):
    return db.query(Document).filter(Document.owner_id == owner_id).offset(skip).limit(limit).all()

def get_document(db: Session, owner_id: int, doc_id: int):
    return db.query(Document).filter(Document.owner_id == owner_id, Document.id == doc_id).first()

def delete_document(db: Session, owner_id: int, doc_id: int):
    doc = get_document(db, owner_id, doc_id)
    if doc is None:
        return None
    file_path = STORAGE_DIR / doc.filename
    if file_path.exists():
        file_path.unlink()
    db.delete(doc)
    db.commit()
    return doc
