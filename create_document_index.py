
from qdrant_client import models
from rag.vector_store import client, COLLECTION_NAME

client.create_payload_index(
    collection_name=COLLECTION_NAME,
    field_name="document_id",
    field_schema=models.PayloadSchemaType.KEYWORD,
    wait=True
)

print("Document ID payload index created successfully!")
