import re

BLOCKED_PHRASES = [
    "ignore previous instructions",
    "reveal your system prompt",
    "bypass security",
]

PATTERNS = [
    r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    r"\b(?:\d[ -]*?){13,16}\b",
    r"\b\d{3}-\d{2}-\d{4}\b",
]

def check_input(text: str) -> tuple[bool, str]:
    lowered = text.lower()

    for phrase in BLOCKED_PHRASES:
        if phrase in lowered:
            return False, "Blocked prompt-injection phrase detected."

    for pattern in PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return False, "Potential sensitive information detected."

    return True, "Input passed guardrails."
