
from sqlalchemy.orm import Session

from database.models import Document


def save_document_metadata(
    db: Session,
    document_id: str,
    filename: str,
    file_type: str,
    chunking_strategy: str,
    chunk_count: int,
    character_count: int
) -> None:
    """Save document metadata in MariaDB."""

    document = Document(
        document_id=document_id,
        filename=filename,
        file_type=file_type,
        chunking_strategy=chunking_strategy,
        chunk_count=chunk_count,
        character_count=character_count
    )

    db.add(document)
    db.commit()
