
import json

from pydantic import BaseModel

from core.gemini_client import client, MODEL_NAME


class BookingDetails(BaseModel):
    candidate_name: str | None
    email: str | None
    interview_date: str | None
    interview_time: str | None


def extract_booking_details(
    conversation: str
) -> BookingDetails:
    """
    Extract interview booking details from a conversation.
    """

    prompt = f"""
You are an interview booking assistant.

Extract the booking details explicitly provided by the user
from the conversation below.

Rules:
- Extract only information explicitly provided.
- Never invent missing information.
- Do not assume a date or time.
- Use YYYY-MM-DD for dates when unambiguous.
- Use HH:MM in 24-hour format for times when unambiguous.
- Return null for missing details.

Conversation:
{conversation}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": BookingDetails
        }
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return BookingDetails.model_validate_json(response.text)
