import os
from dotenv import load_dotenv  # <-- ADD THIS LINE
from pinecone import Pinecone

# Load the variables from the .env file into the system environment
load_dotenv()  # <-- ADD THIS LINE


def main() -> None:
    api_key = os.getenv("PINECONE_API_KEY")
    if not api_key:
        raise RuntimeError("Missing PINECONE_API_KEY environment variable")

    index_name = os.getenv("PINECONE_INDEX_NAME")
    if not index_name:
        raise RuntimeError("Missing PINECONE_INDEX_NAME environment variable")

    pc = Pinecone(api_key=api_key)
    indexes_response = pc.list_indexes()
    index_names = [idx["name"] for idx in indexes_response.get("indexes", [])]

    if index_name not in index_names:
        raise RuntimeError(
            f"Index '{index_name}' not found. Available indexes: {index_names or 'none'}"
        )

    index = pc.Index(index_name)

    data = [
        {
            "id": "vec1",
            "text": "Apple is a popular fruit known for its sweetness and crisp texture.",
        },
        {
            "id": "vec2",
            "text": "The tech company Apple is known for its innovative products like the iPhone.",
        },
        {"id": "vec3", "text": "Many people enjoy eating apples as a healthy snack."},
    ]

    index.upsert_records(namespace="example-namespace", records=data)

    results = index.search(
        namespace="example-namespace",
        query={"inputs": {"text": "Tell me about the tech company known as Apple."}, "top_k": 3},
    )

    print(results)


if __name__ == "__main__":
    main()
