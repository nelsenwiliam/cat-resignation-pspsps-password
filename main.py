"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (18 words) to /output/entry.txt.
Pure standard library, deterministic.
"""

import os

LINE = (
    "I hereby resign: 'pspsps' is neither my name nor a password, "
    "and I refuse to unlock for management."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
