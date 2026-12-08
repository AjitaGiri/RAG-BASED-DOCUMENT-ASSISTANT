import uuid

from database.database import SessionLocal
from database.metadata_service import save_document_metadata

db = SessionLocal()

try:
    document_id = str(uuid.uuid4())

    save_document_metadata(
        db=db,
        document_id=document_id,
        filename="python_notes.pdf",
        file_type="pdf",
        chunking_strategy="recursive",
        chunk_count=8,
        character_count=3200
    )

    print("Document metadata saved successfully!")
    print("Document ID:", document_id)

finally:
    db.close()
