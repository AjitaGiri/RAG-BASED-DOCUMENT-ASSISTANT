# PalmMind – AI Document Assistant

An AI-powered document assistant built with FastAPI that allows users to upload PDF and TXT documents, retrieve relevant information through Retrieval-Augmented Generation (RAG), and book interviews through a conversational interface.

## Features

### 1. Document Ingestion

- Upload PDF and TXT documents.
- Extract text from uploaded documents.
- Supports two chunking strategies:
  - Fixed-size chunking
  - Recursive chunking
- Generate text embeddings using Sentence Transformers.
- Store document chunks and vectors in Qdrant.
- Store document metadata in MariaDB.

### 2. Conversational RAG

- Ask questions about uploaded documents.
- Retrieve relevant document chunks using vector similarity search.
- Generate contextual answers using Google Gemini.
- Maintain conversation history using Redis.
- Supports document-specific retrieval.

### 3. Interview Booking

- Collect candidate name, email, interview date, and time through conversation.
- Extract structured booking information using an LLM.
- Ask for user confirmation before saving booking details.
- Store confirmed bookings in MariaDB.

## Technology Stack

| Component            | Technology            |
| -------------------- | --------------------- |
| Backend Framework    | FastAPI               |
| Programming Language | Python                |
| LLM                  | Google Gemini         |
| Embedding Model      | Sentence Transformers |
| Vector Database      | Qdrant                |
| Relational Database  | MariaDB               |
| ORM                  | SQLAlchemy            |
| Conversation Memory  | Redis                 |
| Document Processing  | PyMuPDF               |

## Project Structure

```text
palm_mind_assignment/
│
├── booking/
│   ├── booking_extractor.py
│   ├── booking_flow.py
│   └── booking_service.py
│
├── core/
│   └── gemini_client.py
│
├── database/
│   ├── database.py
│   ├── metadata_service.py
│   └── models.py
│
├── documents/
│   ├── chunking.py
│   └── document_processor.py
│
├── memory/
│   ├── chat_memory.py
│   └── redis_client.py
│
├── rag/
│   ├── embedding.py
│   ├── rag_service.py
│   ├── retrieval.py
│   └── vector_store.py
│
├── tests/
│
├── main.py
├── schemas.py
├── create_document_index.py
├── requirements.txt
└── README.md
```

## Setup and Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd palm_mind_assignment
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables



```
Create a `.env` file in the project root and add the required API keys and database connection settings before running the application.
```

5. Run the Application

```bash
uvicorn main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

Access the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint              | Description                                   |
| ------ | --------------------- | --------------------------------------------- |
| GET    | `/`                 | Welcome endpoint                              |
| POST   | `/documents/upload` | Upload and process PDF/TXT documents          |
| POST   | `/chat`             | Ask questions about uploaded documents        |
| POST   | `/booking`          | Interact with the interview booking assistant |

### Document Upload

The document ingestion endpoint accepts:

- A PDF or TXT file.
- A chunking strategy: `fixed` or `recursive`.

The processed document chunks are embedded and stored in Qdrant, while document metadata is stored in MariaDB.

### Conversational RAG

The chat endpoint accepts a message, conversation ID, and optional document ID. It retrieves relevant document chunks and generates a contextual response using Google Gemini.

Redis is used to maintain conversation history.

### Interview Booking

The booking endpoint collects the candidate's:

- Name
- Email
- Interview date
- Interview time

The extracted information is confirmed before being stored in MariaDB.

## Running Tests

The project includes tests covering different components, including:

- Document chunking
- Embedding generation
- Vector storage and retrieval
- Database operations
- Redis conversation memory
- RAG functionality
- Interview booking

Run the tests using:

```bash
pytest
```

## Security

- API keys and database credentials are managed through environment variables.
- The `.env` file is excluded from version control.
- Virtual environments and generated Python cache files are excluded from version control.

## Project Scope

This project focuses on backend API development and demonstrates document ingestion, custom Retrieval-Augmented Generation, conversational memory, vector search, and LLM-based interview booking.

No frontend is included, in accordance with the assignment requirements.
