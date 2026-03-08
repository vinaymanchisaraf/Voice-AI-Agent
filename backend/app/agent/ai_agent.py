from app.agent.tools import (
    detect_intent,
    handle_booking,
    handle_reschedule,
    handle_cancel
)

from app.memory.memory_manager import (
    save_conversation,
    get_history
)

def process_user_input(user_id, text):

    history = get_history(user_id)

    intent = detect_intent(text)

    if intent == "book":
        response = handle_booking(text)

    elif intent == "reschedule":
        response = handle_reschedule(text)

    elif intent == "cancel":
        response = handle_cancel(text)

    else:
        response = "Sorry, I did not understand. Can you repeat?"

    save_conversation(user_id, text, response)

    return response