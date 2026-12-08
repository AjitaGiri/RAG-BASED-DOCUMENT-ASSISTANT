
from typing import TypedDict

from qdrant_client.models import Filter, FieldCondition, MatchValue

from rag.embedding import generate_embedding
from rag.vector_store import client, COLLECTION_NAME


class RetrievedChunk(TypedDict):
    text: str
    document_id: str
    chunk_index: int
    score: float


def retrieve_relevant_chunks(
    query: str,
    limit: int = 3,
    document_id: str | None = None
) -> list[RetrievedChunk]:
    """Retrieve the most relevant document chunks."""

    # 1. Convert the user's question into an embedding
    query_vector = generate_embedding(query)

    # 2. Filter by document ID if one is provided
    query_filter = None

    if document_id:
        query_filter = Filter(
            must=[
                FieldCondition(
                    key="document_id",
                    match=MatchValue(value=document_id)
                )
            ]
        )

    # 3. Search Qdrant for similar vectors
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=query_filter,
        limit=limit,
        with_payload=True
    )

    # 4. Extract the original text and metadata
    results: list[RetrievedChunk] = []

    for point in response.points:
        payload = point.payload or {}

        if not payload.get("text"):
            continue

        results.append({
            "text": str(payload["text"]),
            "document_id": str(payload.get("document_id", "")),
            "chunk_index": int(payload.get("chunk_index", 0)),
            "score": float(point.score)
        })

    return results
