from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from .db import SessionLocal, init_db
from .models import Profile
from .vector_store import FaissVectorStore

# Initialize app
app = FastAPI(title="RAG Profile Search")

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can replace "*" with ["http://localhost:3000"] for stricter control
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure DB + vector store ready
init_db()
store = FaissVectorStore()

# Request/Response models
class SearchRequest(BaseModel):
    query: str
    k: int = 5

class SearchResult(BaseModel):
    id: int
    name: str
    title: str | None = None
    location: str | None = None
    experience: str | None = None
    skills: str | None = None
    summary: str | None = None
    score: float | None = None

# Search endpoint (used by React frontend)
@app.post("/search", response_model=List[SearchResult])
def search(req: SearchRequest):
    if not req.query or not req.query.strip():
        raise HTTPException(status_code=400, detail="Empty query")
    hits = store.search(req.query, k=req.k)
    db = SessionLocal()
    results = []
    try:
        for pid, score in hits:
            p = db.query(Profile).filter(Profile.id == pid).first()
            if p:
                results.append(SearchResult(**p.to_dict(), score=score))
    finally:
        db.close()
    return results

# Simple health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}
