"""Write the funniest one-line excuse for being late to work.

The judged text is a single line, at most 160 characters: the elevator
ran a team-building exercise between floors.
"""

import os

LINE = (
    "I left on time, but my elevator held a team-building exercise between "
    "floors, complete with trust falls and one very committed coworker named Dave."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
