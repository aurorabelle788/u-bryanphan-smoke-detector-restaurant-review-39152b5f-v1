"""Smoke Detector Restaurant Review — entry program.

Writes a kitchen smoke detector's one-line restaurant review of a
burnt dinner to /output/entry.txt. Standard library only,
deterministic, no network.

How the joke is built, beat by beat:
- The star rating opens the line, so the restaurant-review voice
  lands in the first character, before any setup.
- "I screamed for 15 minutes" is the detector doing its one job,
  with a specific duration instead of a vague "ages".
- The grievance twist: the cook fans the detector with a tea towel
  "like I was the problem" — the alarm is treated as the nuisance
  while the actual disaster, his 'golden' chicken turning to
  charcoal, sits ignored on the stove. That injustice is the laugh
  every home cook recognises.
- The review closes by awarding five stars to the emergency pizza,
  the rescue meal that replaced dinner, so the funniest, most
  relatable image is the last thing read.
"""

import os

MAX_CHARS = 180  # gate cap from competition.yaml

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 I screamed for 15 minutes, got fanned with a tea "
    "towel like I was the problem, while his 'golden' chicken "
    "became charcoal. Five stars for the emergency pizza."
)


def validate(line: str) -> None:
    """Self-check against the gate: 1-180 chars, one line, not blank."""
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars over cap"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert line.strip(), "must not be only whitespace"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Exact bytes every run: the line alone, no trailing newline.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
