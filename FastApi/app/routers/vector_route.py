from fastapi import APIRouter
from app.services.vector_service import insert_vectors, search_vectors

router = APIRouter()

@router.post("/load")
def load_vectors():
    insert_vectors()
    return {"status": "ok"}

@router.get("/search")
def search(q: str):
    return search_vectors(q)