#!/usr/bin/env python3
"""One Funny Line — writes a single joke to /output/entry.txt."""

import os

LINE = (
    "The runbook says never restart the database on a Monday. "
    "The on-call restarted it on a Monday — and 3,412 users "
    "refreshed a status page that just says 'oops' in 14 languages."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
