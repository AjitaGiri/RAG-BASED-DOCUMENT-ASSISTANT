from uuid import uuid4
from rag.vector_store import create_collection, store_chunks

create_collection()

document_id = str(uuid4())

chunks = [
    "Python is a programming language.",
    "SQL is used to manage relational databases."
]

store_chunks(chunks, document_id)

print("Test completed!")
print("Document ID:", document_id)