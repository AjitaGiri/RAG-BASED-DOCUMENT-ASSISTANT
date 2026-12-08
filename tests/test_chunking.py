from documents.chunking import fixed_size_chunking,recursive_chunking



sample_text = """
Python is a programming language.

SQL is used for database management.

Machine learning identifies patterns in data.

FastAPI is used to build backend APIs.
"""


print("FIXED SIZE CHUNKING")

fixed_chunks = fixed_size_chunking(
    sample_text,
    chunk_size=60,
    chunk_overlap=10
)

for i, chunk in enumerate(fixed_chunks, start=1):
    print(f"\nChunk {i}: {chunk}")


print("\nRECURSIVE CHUNKING")

recursive_chunks = recursive_chunking(
    sample_text,
    chunk_size=60,
    chunk_overlap=10
)

for i, chunk in enumerate(recursive_chunks, start=1):
    print(f"\nChunk {i}: {chunk}")
