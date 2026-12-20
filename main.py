"""Write the one-line birthday excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I told everyone at dinner it was your birthday, made the whole table "
    "sing, and only noticed at dessert that the one person missing from "
    "your birthday dinner was you."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of at most 200 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
