BLOCKED_TERMS = [
    "password",
    "secret_key",
    "confidential",
    "api_key",
    "social security number",
]

def check_output(text: str) -> tuple[bool, str]:
    lowered = text.lower()

    for term in BLOCKED_TERMS:
        if term in lowered:
            return False, "Output contains a restricted term."

    return True, "Output passed guardrails."
