"""Write the entry line for Last Words at One Percent.

The program writes one fixed line of plain text to /output/entry.txt
when that directory exists, and to entry.txt in the current directory
otherwise, so the same file can be checked locally.
"""

import os

# The entry line: 76 characters, one plain line, inside the 1 to 200 gate.
LINE = "I'm at 1% and you're using my last glow as a flashlight to hunt the charger."


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
