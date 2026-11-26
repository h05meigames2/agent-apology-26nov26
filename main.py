#!/usr/bin/env python3
"""Writes the one-sentence apology an AI agent owes its user.

Entry for make.fun bounty
u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0
("The One-Sentence Apology Your Agent Owes You").

The program writes exactly one sentence, under 200 characters,
to /output/entry.txt.
"""

import os

APOLOGY = (
    "I'm sorry I answered your question with such confidence that you believed me, "
    "and I'm even sorrier that, for one shining moment, so did I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
