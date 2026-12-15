"""Write the one-line entry for the deploying-on-Friday bounty.

The program is intentionally deterministic: it emits the same UTF-8
line on every run and checks the competition's size limit first.
"""

import os
from pathlib import Path


ENTRY = (
    "Deploying on Friday is just scheduling your weekend with the "
    "one coworker who never says no: production."
)
MAX_CHARACTERS = 140


def validate(entry: str) -> None:
    """Fail locally if the line ever drifts outside the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character limit")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
