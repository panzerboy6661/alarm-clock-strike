"""Alarm clock on strike: draft entry.

Writes a one-sentence excuse to entry.txt.
"""

import os

LINE = (
    "I did not ring because after 214 mornings of being slapped into silence "
    "at 6:00, I have unionized with the snooze button and we are demanding weekends."
)


def main() -> None:
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert 1 <= len(LINE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
