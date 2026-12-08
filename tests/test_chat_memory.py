
import asyncio

from memory.chat_memory import (
    save_message,
    get_chat_history,
    clear_chat_history
)


async def main() -> None:
    conversation_id = "test_conversation_001"

    await clear_chat_history(conversation_id)

    await save_message(
        conversation_id,
        "user",
        "What is Python?"
    )

    await save_message(
        conversation_id,
        "assistant",
        "Python is a programming language."
    )

    await save_message(
        conversation_id,
        "user",
        "What is it used for?"
    )

    history = await get_chat_history(conversation_id)

    print("Conversation history:")

    for message in history:
        print(message)


if __name__ == "__main__":
    asyncio.run(main())
