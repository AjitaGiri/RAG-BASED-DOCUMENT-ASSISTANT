
from rag.retrieval import retrieve_relevant_chunks

question = "What is Python used for?"

results = retrieve_relevant_chunks(
    query=question,
    limit=3
)

print("User question:", question)
print("\nRetrieved chunks:")

for result in results:
    print("--------------------------")
    print("Text:", result["text"])
    print("Document ID:", result["document_id"])
    print("Chunk index:", result["chunk_index"])
    print("Similarity score:", result["score"])
