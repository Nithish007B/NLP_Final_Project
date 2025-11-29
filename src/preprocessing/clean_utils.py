import re

def clean_text(text: str) -> str:
    """
    Very simple cleaner:
    - lowercases
    - removes non-letters
    - collapses extra spaces
    """
    if not isinstance(text, str):
        return ""

    # lowercase
    text = text.lower()

    # keep only letters and spaces
    text = re.sub(r"[^a-z\s]", " ", text)

    # collapse multiple spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
