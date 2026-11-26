"""Green Tests, Nothing Works: The Excuse Contest.

Writes the single best one-line excuse to /output/entry.txt.
Python 3.13, standard library only.
"""

from pathlib import Path

LINE = "All 412 tests are green and the app works perfectly, as long as nobody clicks anything."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
