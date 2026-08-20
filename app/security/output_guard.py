MAX_RESPONSE_LENGTH = 5000


def validate_response(response: str) -> bool:
    if not isinstance(response, str):
        return False

    if not response.strip():
        return False

    if len(response) > MAX_RESPONSE_LENGTH:
        return False

    return True


def safe_response(response: str) -> str:
    if validate_response(response):
        return response

    return (
        "I'm sorry, but I couldn't safely generate a response. "
        "Please contact support."
    )