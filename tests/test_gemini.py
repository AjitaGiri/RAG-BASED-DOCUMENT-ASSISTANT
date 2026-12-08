from core.gemini_client import generate_response

prompt = "Explain Python in three simple sentences."

answer = generate_response(prompt)

print("Gemini response:")
print(answer)