# SPDX-License-Identifier: MIT
import os

TEXT = (
    "fifth snooze: your daughter charged me $30 to scream at 7:40, "
    "she is now your alarm with braids"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
