import os
from uuid import uuid4
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
from rag.embedding import generate_embedding

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

if not QDRANT_URL or not QDRANT_API_KEY:
    raise RuntimeError("Qdrant credentials are missing from .env")

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

COLLECTION_NAME = "documents"


def create_collection() -> None:
    """Create the document collection if it doesn't exist."""

    if client.collection_exists(COLLECTION_NAME):
        print("Collection already exists.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )

    print("Collection created successfully!")


def store_chunks(chunks: list[str], document_id: str) -> None:
    points = []

    for index, chunk in enumerate(chunks):
        vector = generate_embedding(chunk)

        point = models.PointStruct(
            id=str(uuid4()),
            vector=vector,
            payload={
                "document_id": document_id,
                "chunk_index": index,
                "text": chunk
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Successfully stored {len(points)} chunks.")
