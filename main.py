"""The alarm clock's own excuse for not waking you, in one line."""

import os

LINE = (
    "I did ring at seven; you hit snooze with the confidence of a man "
    "defusing a bomb, so I assumed you had a plan."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
