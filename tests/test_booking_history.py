import asyncio
from memory.chat_memory import get_chat_history

async def main():
    history = await get_chat_history("booking_test_001")
    print(history)

asyncio.run(main())