"""Write one 3 PM text from an empty desk mug begging for a refill.

Design: the mug does not plead generically about being empty. It texts
like a deadpan hostage negotiator who happens to be holding the owner's
favorite spoon, so the refill request lands as the punchline: coffee in
five minutes, and the spoon walks free. Every element the judge brief
asks for is explicit in the text itself -- 3pm, an empty mug stuck on
the desk, and a direct ask for a coffee refill -- in one clean joke.
"""

import os
from pathlib import Path

TEXT = (
    "3pm. Your empty mug here, still on your desk. "
    "I have your favorite spoon. "
    "Refill me with coffee in five minutes and the spoon walks free."
)

# The bounty gate accepts one text of 1-160 characters.
MAX_CHARS = 160


def output_path() -> Path:
    """Return entry.txt inside MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    # Guard the gate locally: 1-160 characters, not only whitespace.
    assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
