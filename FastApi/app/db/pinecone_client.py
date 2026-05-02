from pinecone import Pinecone
from app.core.config import settings

def get_pinecone_index():
    if not settings.PINECONE_API_KEY:
        raise RuntimeError("Missing PINECONE_API_KEY")

    if not settings.PINECONE_INDEX_NAME:
        raise RuntimeError("Missing PINECONE_INDEX_NAME")

    pc = Pinecone(api_key=settings.PINECONE_API_KEY)

    indexes = pc.list_indexes().get("indexes", [])
    names = [i["name"] for i in indexes]

    if settings.PINECONE_INDEX_NAME not in names:
        raise RuntimeError(f"Index not found: {names}")

    return pc.Index(settings.PINECONE_INDEX_NAME)