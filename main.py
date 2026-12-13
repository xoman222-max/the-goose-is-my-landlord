"""Emit the entry line for the funniest-excuse-for-being-late bounty."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 a goose took my parking spot hostage, "
    "and negotiations ended with me paying it 2 croissants every Monday."
)


def main() -> None:
    # The gate wants a single line of 1-200 characters.
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
