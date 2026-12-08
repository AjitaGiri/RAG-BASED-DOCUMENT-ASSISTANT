from sentence_transformers import SentenceTransformer

# Load the pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embedding(text: str) -> list[float]:
    
    embedding = model.encode(text)

    return embedding.tolist()
