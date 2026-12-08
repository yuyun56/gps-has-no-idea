"""Entry for make.fun: 'The GPS Has No Idea Where You Are'.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
completely lost driver, to /output/entry.txt.
"""

import os

ENTRY = (
    "Recalculating\u2026 for the ninth time. At this point I'm not navigating "
    "anymore, I'm just cheerfully narrating your decisions until one "
    "accidentally works."
)
# The joke: the GPS has given up on directions and settled into its new
# job as a calm, chirpy narrator of the driver's choices — still in the
# exact register a navigation unit uses ("Recalculating\u2026"), still
# cheerfully confident, and honest about who is really steering now.


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1 to 200 characters, not only whitespace,
    exactly one line."""
    if not text or not text.strip():
        return False
    if len(text) > 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")
    return True


def main() -> None:
    assert validate(ENTRY), "entry fails the gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Fallback for local runs without permission to create /output.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
