#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt.

Draft notes (fresh authoring):
- The speaker is the pillow itself, filing its complaint at last.
- Pillow-only grievances to work with: being flipped for the cold
  side, punched into shape at midnight, blamed for neck pain,
  exiled to the floor, and soaked in drool.
- Punchline idea: it wants a separation, to the guest room.
- Hard gate: UTF-8 text, 1 to 160 characters, one sentence,
  no links, no handles, no personal details.
"""

# Final line, after two revisions: the first draft ran 161
# characters, one over the gate, and a "filing for separation"
# version with a full first-person opening ran 166. Dropping the
# opening subject gives the grievances a charge-sheet rhythm —
# flipped, punched, blamed — and "filing" echoes a complaint
# finally being lodged. 146 characters, one sentence, no links
# or handles, and every grievance is one only a pillow carries.
LINE = (
    "Flipped for the cold side, punched into shape, blamed for "
    "your neck for years — I'm filing for separation, to the "
    "guest room, where nobody drools."
)


def main() -> None:
    """Write the complaint line to the grader's output file."""
    import os

    text = LINE.strip()
    # Self-check against the gate before writing anything.
    assert 1 <= len(text) <= 160, f"line is {len(text)} characters"
    assert text.count(".") == 1 and text.endswith(".")
    assert "http" not in text and "@" not in text

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        # Local fallback so the program can be tried outside grading.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()
