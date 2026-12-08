import json
import re
from datetime import date, datetime

from sqlalchemy.orm import Session

from booking.booking_extractor import extract_booking_details
from booking.booking_service import save_booking
from memory.chat_memory import get_chat_history, save_message
from memory.redis_client import redis_client


async def handle_booking_message(
    conversation_id: str,
    message: str,
    db: Session
) -> str:
    """Manage a multi-turn interview booking conversation."""

    # Save the latest user message
    await save_message(conversation_id, "user", message)

    # Check whether booking details are awaiting confirmation
    pending_key = f"booking:pending:{conversation_id}"
    pending_data = await redis_client.get(pending_key)

    confirmation = message.strip().lower()

    # Save only after explicit confirmation
    if pending_data and confirmation in {
        "yes", "yes confirm", "confirm", "confirm booking"
    }:
        details = json.loads(pending_data)

        booking = save_booking(
            db=db,
            conversation_id=conversation_id,
            candidate_name=details["candidate_name"],
            email=details["email"],
            interview_date=date.fromisoformat(
                details["interview_date"]
            ),
            interview_time=datetime.strptime(
                details["interview_time"], "%H:%M"
            ).time()
        )

        await redis_client.delete(pending_key)

        answer = (
            f"Your interview booking has been confirmed! "
            f"Your booking ID is {booking.booking_id}."
        )

        await save_message(conversation_id, "assistant", answer)
        return answer

    # Allow the user to cancel the pending confirmation
    if pending_data and confirmation in {"no", "cancel"}:
        await redis_client.delete(pending_key)

        answer = (
            "Okay, I haven't saved your booking. "
            "You can provide the corrected details whenever you're ready."
        )

        await save_message(conversation_id, "assistant", answer)
        return answer

    # Retrieve conversation history
    history = await get_chat_history(conversation_id)

    # Extract only messages written by the user
    user_conversation = "\n".join(
        f"USER: {item['content']}"
        for item in history
        if item["role"] == "user"
    )

    # Extract booking details using Gemini
    details = extract_booking_details(user_conversation)

    name = details.candidate_name
    email = details.email
    interview_date = details.interview_date
    interview_time = details.interview_time

    # Validate email
    if email and not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ):
        answer = "That email address doesn't look valid. Could you provide it again?"
        await save_message(conversation_id, "assistant", answer)
        return answer

    # Validate date
    if interview_date:
        try:
            parsed_date = date.fromisoformat(interview_date)
            if parsed_date < date.today():
                raise ValueError
        except ValueError:
            answer = (
                "That interview date is invalid or in the past. "
                "Please provide a future date in YYYY-MM-DD format."
            )
            await save_message(conversation_id, "assistant", answer)
            return answer

    # Validate time
    if interview_time:
        try:
            datetime.strptime(interview_time, "%H:%M")
        except ValueError:
            answer = (
                "Please provide a valid interview time, "
                "for example 10:30 or 14:00."
            )
            await save_message(conversation_id, "assistant", answer)
            return answer

    # Find the first missing field
    missing_fields = {
        "name": name,
        "email": email,
        "interview date": interview_date,
        "interview time": interview_time
    }

    for field, value in missing_fields.items():
        if not value or not value.strip():
            answer = f"Could you please provide your {field}?"
            await save_message(conversation_id, "assistant", answer)
            return answer

    # All details are present: prepare confirmation
    booking_data = {
        "candidate_name": name,
        "email": email,
        "interview_date": interview_date,
        "interview_time": interview_time
    }

    await redis_client.set(
        pending_key,
        json.dumps(booking_data),
        ex=86400
    )

    answer = (
        "Please confirm your interview details:\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Date: {interview_date}\n"
        f"Time: {interview_time}\n\n"
        "Would you like to confirm this booking? "
        "Reply YES to confirm or NO to cancel."
    )

    await save_message(conversation_id, "assistant", answer)

    return answer
