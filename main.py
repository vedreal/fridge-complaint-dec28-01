"""Write the fridge's one-line complaint to /output/entry.txt.

Entry for the make.fun competition "Your Fridge's Funniest One-Line
Complaint About You". The line is fixed, so every run writes identical
bytes: one line, well under the 280-character gate.
"""

import os
from pathlib import Path

LINE = (
    "Somehow I became witness protection for your vegetables: "
    "spinach checks into my crisper full of hope, turns to soup in a bag, "
    "and you swear you've never met it."
)


def main() -> None:
    # Gate self-check: one line, 1-280 characters including the line end.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) + 1 <= 280
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
