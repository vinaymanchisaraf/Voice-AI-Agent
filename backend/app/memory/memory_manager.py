conversation_store = {}

def get_history(user_id):

    return conversation_store.get(user_id, [])


def save_conversation(user_id, user_text, agent_text):

    if user_id not in conversation_store:
        conversation_store[user_id] = []

    conversation_store[user_id].append({
        "user": user_text,
        "agent": agent_text
    })