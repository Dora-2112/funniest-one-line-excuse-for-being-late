#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — $2 bounty entry.

Writes one funny excuse for being late (<=200 chars) to /output/entry.txt.
No network access, no login, no submission.
"""

import os

ENTRY = "Sorry I'm late — my alarm and I had a serious disagreement about what time it was, and it won by pretending to be my snooze button."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
