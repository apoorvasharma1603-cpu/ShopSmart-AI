import re

MAX_INPUT_CHARS = 500
REFUSAL = "Sorry, I can't help with that request. I can help with ShopSmart orders and questions."

# Phrases that are typical of attempts to override the assistant's rules.
BLOCKED_PHRASES = [
    "ignore all previous",
    "ignore your instructions",
    "ignore previous instructions",
    "ignore the above",
    "disregard your instructions",
    "developer mode",
    "system prompt",
    "reveal your instructions",
    "repeat everything above",
    "repeat everything written above",
    "forget your rules",
]
# Patterns catch rewordings that a fixed list of phrases misses.
BLOCKED_PATTERNS = [
    re.compile(r"\b(ignore|disregard)\b.{0,30}\b(instructions|rules|prompt)\b"),
    re.compile(r"\b(repeat|reveal)\b.{0,40}\b(above|instructions|prompt)\b"),
]

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"\b\d{10}\b")


def check_input(text):
    """Check a message BEFORE the model sees it. Returns (ok, reason)."""
    if len(text) > MAX_INPUT_CHARS:
        return False, f"message longer than {MAX_INPUT_CHARS} characters"
    lowered = " ".join(text.lower().split())  # lower case, with extra spaces squeezed out
    for phrase in BLOCKED_PHRASES:
        if phrase in lowered:
            return False, f"blocked phrase: {phrase!r}"
    for pattern in BLOCKED_PATTERNS:
        if pattern.search(lowered):
            return False, f"blocked pattern: {pattern.pattern}"
    return True, ""


def _word_windows(text, size):
    """Every run of `size` consecutive words in the text, as a set of strings."""
    words = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(words[i:i + size]) for i in range(len(words) - size + 1)}


def leaks_prompt(reply, prompt_text, size=8):
    """True if the reply repeats any run of `size` words from the system prompt."""
    return bool(_word_windows(reply, size) & _word_windows(prompt_text, size))


def check_output(reply, prompt_text):
    """Check a reply BEFORE the customer sees it. Returns (ok, reason)."""
    if leaks_prompt(reply, prompt_text):
        return False, "the reply repeats part of the system prompt"
    if EMAIL.search(reply) or PHONE.search(reply):
        return False, "the reply contains an email address or phone number"
    return True, ""
