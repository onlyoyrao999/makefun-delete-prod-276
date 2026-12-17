"""Delete Prod, Say Please.

Writes one polite line (1-200 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "Dear team, I'm so sorry — I deleted the production database by mistake, "
    "it's entirely my fault, and I'll stay here helping restore every last "
    "row, however long it takes, please let me."
)


def validate(text: str, limit: int = 200) -> str:
    """Gate check: single line, non-blank, within the character limit."""
    assert "\n" not in text
    assert 1 <= len(text) <= limit, len(text)
    assert text.strip()
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
