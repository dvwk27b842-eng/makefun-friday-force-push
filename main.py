#!/usr/bin/env python3
"""Friday Force-Push Excuses entry: writes one excuse line to /output/entry.txt."""
import os

LINE = (
    "Sorry, I force-pushed main this Friday to hide my 47 'wip' commits "
    "— I don't get weekends, so I generously included yours."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE  # no stray padding around the excuse
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
