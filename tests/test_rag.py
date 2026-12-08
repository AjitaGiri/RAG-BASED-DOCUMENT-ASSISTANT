
import asyncio

from rag.rag_service import get_rag_response

async def main() -> None:
    conversation_id = "rag_test_002"

    questions = [
        "What is Python?",
        "What is SQL used for?",
        "What programming language did I ask about first?"
    ]

    for question in questions:
        answer = await get_rag_response(
            question=question,
            conversation_id=conversation_id
        )

        print("\nUser:", question)
        print("Assistant:", answer)


if __name__ == "__main__":
    asyncio.run(main())