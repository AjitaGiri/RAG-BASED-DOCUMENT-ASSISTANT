
import json

from redis.asyncio import Redis

from memory.redis_client import redis_client


async def save_message(
    conversation_id: str,
    role: str,
    content: str
) -> None:
    """Save one message in a conversation."""

    key = f"chat:{conversation_id}"

    message = {
        "role": role,
        "content": content
    }

    await redis_client.rpush(
        key,
        json.dumps(message)
    )


async def get_chat_history(
    conversation_id: str
) -> list[dict[str, str]]:
    """Retrieve all messages from a conversation."""

    key = f"chat:{conversation_id}"

    messages = await redis_client.lrange(key, 0, -1)

    return [
        json.loads(message)
        for message in messages
    ]


async def clear_chat_history(
    conversation_id: str
) -> None:
    """Delete a conversation's history."""

    key = f"chat:{conversation_id}"

    await redis_client.delete(key)
