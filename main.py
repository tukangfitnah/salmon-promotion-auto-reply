#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The joke runs on office logic bent by cat priorities: the owner Dan is
away until Monday, so the cat has held a staffing review of its own
household. The neighbor who brings salmon gets promoted, and Dan --
the one who left -- returns on probation. No puns, no meowing; the
cat sounds like a manager whose entire criteria is who feeds it best.
"""

import os

# Intent: keep it deadpan and managerial -- "probation" is the punch,
# so nothing after it explains the joke.
LINE = (
    "Auto-reply: Dan's away till Monday. I've promoted the neighbor "
    "who brings salmon; Dan returns on probation."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
