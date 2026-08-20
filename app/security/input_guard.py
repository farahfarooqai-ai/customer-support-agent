MAX_MESSAGE_LENGTH = 2000


def validate_message(message: str):
    if not isinstance(message, str):
        return False, "Message must be text."

    if not message.strip():
        return False, "Message cannot be empty."

    if len(message) > MAX_MESSAGE_LENGTH:
        return False, "Message is too long."

    return True, "Valid"