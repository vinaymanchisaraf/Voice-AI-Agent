from app.scheduling.appointment_manager import (
    book_appointment,
    cancel_appointment,
    reschedule_appointment
)

def detect_intent(text):

    text = text.lower()

    if "book" in text:
        return "book"

    if "reschedule" in text:
        return "reschedule"

    if "cancel" in text:
        return "cancel"

    return "unknown"


def handle_booking(text):

    doctor = "Dr Sharma"
    time = "10:00 AM"

    result = book_appointment(doctor, time)

    return result


def handle_reschedule(text):

    return reschedule_appointment()


def handle_cancel(text):

    return cancel_appointment()