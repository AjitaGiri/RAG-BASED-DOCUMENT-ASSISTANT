
from rag.embedding import generate_embedding

sample_text = (
    "Python is a programming language "
    "used for data analysis and machine learning."
)

vector = generate_embedding(sample_text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First five values:", vector[:5])
