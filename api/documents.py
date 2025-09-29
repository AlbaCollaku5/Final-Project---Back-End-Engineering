from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status
from sqlalchemy.orm import Session
from database.db_manager import SessionLocal
from schemas.documents import DocumentResponse
from services.document_services import create_document, get_documents, get_document, delete_document
from fastapi.security import OAuth2PasswordBearer
from services.auth_services import decode_access_token
from models.users import User
from fastapi import Header

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    username = payload["sub"]
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

@router.post("/documents/", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Validate file content type and extension
    if not file.filename.lower().endswith((".txt", ".pdf")):
        raise HTTPException(status_code=400, detail="Only .txt and .pdf files are allowed")
    try:
        document = create_document(db, owner_id=current_user.id, upload_file=file)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return document

@router.get("/documents/", response_model=list[DocumentResponse])
def list_documents(
    skip: int = 0,
    limit: int = 10,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    docs = get_documents(db, owner_id=current_user.id, skip=skip, limit=limit)
    return docs

@router.get("/documents/{id}", response_model=DocumentResponse)
def get_document_metadata(
    id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    doc = get_document(db, owner_id=current_user.id, doc_id=id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.delete("/documents/{id}", response_model=DocumentResponse)
def delete_document_route(
    id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    deleted_doc = delete_document(db, owner_id=current_user.id, doc_id=id)
    if not deleted_doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return deleted_doc
