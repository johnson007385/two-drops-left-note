"""Two Drops Left: write the passive-aggressive coffee machine note.

Deterministic, standard library only. The grader reads /output/entry.txt
and checks it is UTF-8 text of 1 to 180 characters.
"""

import os

NOTE = (
    "Thank you for the two drops: just enough to say the pot wasn't "
    "empty, and to make the next brew my job. Teamwork!"
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def build_note() -> str:
    note = NOTE.strip()
    if not note:
        raise ValueError("note must not be empty")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note is {len(note)} chars, limit is {MAX_CHARS}")
    if "\n" in note:
        raise ValueError("note must be a single line")
    # Stay on subject: the note must name the offence it is taped up for.
    if "two drops" not in note:
        raise ValueError("note must mention the two drops")
    # The gate counts characters of UTF-8 text; keep the note plain ASCII
    # so character count and byte count agree for the size tie-break.
    note.encode("ascii")
    return note


def main() -> None:
    note = build_note()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(note)


if __name__ == "__main__":
    main()
