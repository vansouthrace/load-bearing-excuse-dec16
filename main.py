#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry.

Writes one short line to /output/entry.txt, falling back to ./entry.txt
when /output is not writable.
"""

import os

LINE = (
    "Please don't delete the empty cron job I added as a placeholder: "
    "its failure alerts are now the only heartbeat proving the payment "
    "worker is alive, so on-call pages when it goes quiet."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
