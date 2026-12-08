
from rag.retrieval import retrieve_relevant_chunks
from core.gemini_client import generate_response
from memory.chat_memory import get_chat_history, save_message


async def get_rag_response(
    question: str,
    conversation_id: str,
    document_id: str | None = None
) -> str:
    """
    Generate an answer using retrieved document context
    and previous conversation history.
    """

    # 1. Retrieve previous conversation messages
    history = await get_chat_history(conversation_id)

    # 2. Build a retrieval query using recent user questions
    previous_questions = [
        message["content"]
        for message in history
        if message["role"] == "user"
    ][-3:]

    retrieval_query = " ".join(previous_questions + [question])

    # 3. Retrieve relevant document chunks from Qdrant
    retrieved_chunks = retrieve_relevant_chunks(
        query=retrieval_query,
        limit=3,
        document_id=document_id
    )

    context = "\n\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    # 4. Format previous conversation history
    conversation_history = "\n".join(
        f'{message["role"]}: {message["content"]}'
        for message in history[-6:]
    )

    # 5. Construct our own RAG prompt
    prompt = f"""
You are a helpful document assistant.

Answer the user's question using the provided document context.

Rules:
- Use the document context as the source of factual answers.
- If the answer is not available in the context, say so.
- Do not invent information.
- Use conversation history to understand follow-up questions.

Previous conversation:
{conversation_history}

Retrieved document context:
{context}

Current user question:
{question}

Answer:
"""

    # 6. Generate an answer using Gemini
    answer = generate_response(prompt)

    # 7. Save the conversation in Redis
    await save_message(conversation_id, "user", question)
    await save_message(conversation_id, "assistant", answer)

    return answer
