"""Write the explain-job-to-grandma line.

Stress fix: button line never names the modern job,
so criterion one explanation is fragile. This names
computer security in burglar words grandma gets,
then the prince-email sting lands in one sentence.
Plain words only, everyday burglar comparison.
"""

import os

LINE = ("Grandma, I guard companies' computers from burglars, "
        "mostly by telling grown adults not to open emails "
        "from princes.")


def main() -> None:
    """Write the one-sentence line, no trailing newline."""
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    assert len(LINE.split()) <= 25 and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
