
from rag.vector_store import create_collection, store_chunks

sample_chunks = [
    "Python is a programming language.",
    "SQL is used for database management.",
    "Machine learning identifies patterns in data."
]

create_collection()

store_chunks(
    chunks=sample_chunks,
    document_id="test_document_001"
)
