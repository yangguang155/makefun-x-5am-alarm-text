"""The text an alarm clock sends at 5 A.M.

Polite on the surface, a hostage negotiation underneath.
"""

import os

ENTRY = (
    "Good morning. Your dreams were lovely; "
    "I have taken them hostage until you stand up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
