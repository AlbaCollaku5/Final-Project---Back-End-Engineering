# Final Project – Back-End Engineering (Simplified)

## Overview
You will build a **document management API** with **FastAPI**.  
The service will let users upload, view, and delete documents, and add a simple **AI-powered summarization endpoint**.  

This project is a lighter version of the expanded one, focusing only on the **essential features**.

---

## Architecture
- **FastAPI app** with clear separation of concerns (`api/`, `models/`, `schemas/`, `services/`).
- **Database:** SQLite (simpler setup).
- **File storage:** Local folder (`./storage`).
- **Authentication:** JWT-based login (no refresh tokens needed).
- **Summarization:** Simple integration with **OpenAI API** or a fallback method.

---

## Part A — REST API

### A.1 Project Setup
- Basic FastAPI project with routes, models, and schemas.
- `.env` file for secrets (`DATABASE_URL`, `JWT_SECRET`, `OPENAI_API_KEY`).

### A.2 Endpoints
- `POST /register` → Create a user account.  
- `POST /login` → Return JWT access token.  
- `POST /documents/` → Upload a TXT or PDF file.  
- `GET /documents/` → List all uploaded documents (basic pagination optional).  
- `GET /documents/{id}` → Get document metadata.  
- `DELETE /documents/{id}` → Delete a document.  

### A.3 Summarization
- `POST /summarize/{id}` → Summarize the text of a stored document.  
- Use **OpenAI API** if available, else use a simple fallback (extract first 3 sentences).

---

## Part B — Testing

- Write **unit tests** for:
  - Authentication
  - Uploading documents
  - Summarization
- Use `pytest` with `TestClient` from FastAPI.

---

## Documentation
- **README** should include:
  - Setup steps (install, run, test)
  - Example requests with `curl` or Postman
  - Sample JWT token usage

---

## Evaluation Criteria (100 pts)

| Category | Points |
|----------|--------|
API Endpoints (CRUD) | 30 |
Authentication | 20 |
Summarization | 20 |
Testing | 20 |
Documentation | 10 |
**Total** | **100 pts** |

---

## Milestones
1. **Week 1**: Setup + Auth + CRUD documents  
2. **Week 2**: Summarization endpoint + basic tests  
3. **Week 3**: Polish, add docs, finalize project  

---

### What You’ll Practice
- **API Development** with FastAPI  
- **REST basics** (CRUD, status codes)  
- **Authentication** with JWT  
- **AI Integration** at a small scale  
- **Testing** with pytest  

---
