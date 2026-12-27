# SPDX-License-Identifier: MIT
"""Typing Dots, Then Nothing: The One-Liner Contest entry.

One line, at most 140 characters, with one believable personal detail.
Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR and prints it.
"""

import os

ENTRY = (
    "Those dots blinked so long my instant noodles went soft — "
    "either she's drafting a breakup speech or 'ok' felt too risky."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
