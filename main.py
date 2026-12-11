"""Write the letter to a friend after their first crypto mistake.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one letter of 425 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Hey. I know that sick feeling, I have felt it too. The money is gone, "
    "but the lesson is yours to keep, and it is worth more than the trade. "
    "Nobody learns risk from a win. They learn it from the exact night you "
    "are having now. So do this: write down what you believed when you "
    "bought, and what you know now. Then sleep on it. Tomorrow you are "
    "still the same person, just one expensive lesson wiser. And that "
    "counts. I am here."
)

# The sealed gate accepts 1 to 700 characters. Fail loudly here rather
# than shipping a letter the gate would refuse.
if not 1 <= len(LINE) <= 700:
    raise ValueError(f"entry letter is {len(LINE)} characters, must be 1-700")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
