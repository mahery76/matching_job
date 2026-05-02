from app.db.pinecone_client import get_pinecone_index

NAMESPACE = "example-namespace"

def insert_vectors():
    index = get_pinecone_index()

    data = [
        {"id": "vec1", "text": "Apple is a fruit."},
        {"id": "vec2", "text": "Apple is a tech company."},
        {"id": "vec3", "text": "Apples are healthy snacks."},
    ]

    index.upsert_records(namespace=NAMESPACE, records=data)

def search_vectors(query: str):
    index = get_pinecone_index()
    result = index.search(
        namespace=NAMESPACE,    
        query={"inputs": {"text": query}, "top_k": 3}
    )
    print(result)

    return [
        {
            "id": match._id,
            "score": match._score,
            "text": match["fields"]["text"]
        }
        for match in result.result.hits
]