"""Smoke Detector Restaurant Review — entry program.

Writes a kitchen smoke detector's one-line restaurant review of a
burnt dinner to /output/entry.txt. Standard library only,
deterministic, no network. The detector gives one star, notes it
screamed while being fanned with a tea towel, and saves its praise
for the emergency pizza that replaced the charcoal chicken.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 I screamed for 15 minutes, got fanned with a tea "
    "towel like I was the problem, while his 'golden' chicken "
    "became charcoal. Five stars for the emergency pizza."
)

# Gate: 1-180 characters, single line, not only whitespace.
assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
