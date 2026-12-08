
from uuid import uuid4

from sqlalchemy.orm import Session

from database.models import Booking


def save_booking(
    db: Session,
    conversation_id: str,
    candidate_name: str,
    email: str,
    interview_date,
    interview_time
) -> Booking:
    """Save a confirmed interview booking."""

    booking = Booking(
        booking_id=str(uuid4()),
        conversation_id=conversation_id,
        candidate_name=candidate_name,
        email=email,
        interview_date=interview_date,
        interview_time=interview_time
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking
