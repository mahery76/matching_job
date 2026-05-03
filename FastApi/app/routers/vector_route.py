from fastapi import APIRouter
from app.services.vector_service import insert_vectors, search_vectors
from app.helpers.notification import send_slack_notification

router = APIRouter()

@router.post("/load")
def load_vectors():
    insert_vectors()
    return {"status": "ok"}

@router.get("/search")
def search(q: str):
    send_slack_notification("✅ Operation succeeded", "success")
    return search_vectors(q)