"""Suitcase entry: one line, at most 160 characters, suitcase's view.

The whole trip in order: sat on to zip shut, dragged over airport
tiles, crammed with souvenir snow globes, then abandoned by the door
for a week. Grievance list, not a travel brochure.
"""

from pathlib import Path

ENTRY = 'You sat on me to zip me shut, dragged me over airport tiles, crammed me with souvenir snow globes, then left me by the door for a week.'
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160
MAX_WORDS = None
BEATS = ('zip', 'airport', 'souvenir', 'door')


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, cap is {MAX_WORDS}")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"entry lost its {beat!r} beat")
    if "http" in text.lower() or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one spoken line")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"suitcase ready ({len(final)}/{MAX_CHARS} chars, {len(final.split())} words): {final}")


if __name__ == "__main__":
    main()
