#!/usr/bin/env python3
"""Write one oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "My toddler hid my alarm in the rice cooker on 'keep warm' — "
    "I woke up steamed, fluffy, and two hours late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
