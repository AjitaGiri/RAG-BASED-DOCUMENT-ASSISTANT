
from booking.booking_extractor import extract_booking_details


conversation = """
My name is Alex.
My email is alex@example.com.
I want to schedule an interview on December 15, 2026,
at 10:30 AM.
"""

details = extract_booking_details(conversation)

print("Extracted booking details:")
print(details.model_dump())
