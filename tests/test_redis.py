
import asyncio

from memory.redis_client import redis_client


async def main() -> None:
    try:
        response = await redis_client.ping()
        print("Redis connected:", response)

        await redis_client.set("test_message", "Hello Redis!")

        value = await redis_client.get("test_message")
        print("Retrieved value:", value)

    finally:
        await redis_client.aclose()


if __name__ == "__main__":
    asyncio.run(main())
