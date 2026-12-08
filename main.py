from uuid import uuid4
from fastapi import FastAPI,UploadFile,File,HTTPException,Depends,Form
from documents.document_processor import (extract_text_from_pdf,extract_text_from_txt)
from rag.rag_service import get_rag_response
from schemas import ChatRequest, ChatResponse
from booking.booking_flow import handle_booking_message
from sqlalchemy.orm import Session
from database.database import SessionLocal
from documents.chunking import fixed_size_chunking, recursive_chunking
from rag.vector_store import create_collection, store_chunks
from database.metadata_service import save_document_metadata

app=FastAPI()

@app.get("/")
def home():
    return {"message":"Welcome to PalmMind Internship Assignment"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    chunking_strategy: str = Form("recursive"),
    db: Session = Depends(get_db)
):
    filename = file.filename

    if not filename or not filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed"
        )

    if chunking_strategy not in {"fixed", "recursive"}:
        raise HTTPException(
            status_code=400,
            detail="Chunking strategy must be fixed or recursive"
        )

    content = await file.read()

    try:
        if filename.lower().endswith(".pdf"):
            extracted_text = extract_text_from_pdf(content)
            file_type = "pdf"
        else:
            extracted_text = extract_text_from_txt(content)
            file_type = "txt"

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read the document"
        )

    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in document"
        )

    if chunking_strategy == "fixed":
        chunks = fixed_size_chunking(extracted_text)
    else:
        chunks = recursive_chunking(extracted_text)

    document_id = str(uuid4())

    try:
        create_collection()

        store_chunks(
            chunks=chunks,
            document_id=document_id
        )

        save_document_metadata(
            db=db,
            document_id=document_id,
            filename=filename,
            file_type=file_type,
            chunking_strategy=chunking_strategy,
            chunk_count=len(chunks),
            character_count=len(extracted_text)
        )

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Document processing or storage failed"
        ) from exc

    return {
        "message": "Document uploaded successfully",
        "document_id": document_id,
        "filename": filename,
        "chunking_strategy": chunking_strategy,
        "chunk_count": len(chunks),
        "character_count": len(extracted_text)
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    answer = await get_rag_response(
        question=request.message,
        conversation_id=request.conversation_id,
        document_id=request.document_id
    )

    return ChatResponse(
        conversation_id=request.conversation_id,
        answer=answer
    )

@app.post("/booking")
async def booking_chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    answer = await handle_booking_message(
        conversation_id=request.conversation_id,
        message=request.message,
        db=db
    )

    return {
        "conversation_id": request.conversation_id,
        "answer": answer
    }