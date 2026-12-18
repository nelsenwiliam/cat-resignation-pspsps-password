"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line to /output/entry.txt.
Pure standard library, deterministic. The line is validated against
the competition gate (1-200 characters, not only whitespace) and the
task limit (at most 25 words, a single line) before it is written,
so a future edit that breaks either rule fails loudly here instead
of silently scoring zero at the gate.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200
MAX_WORDS = 25

# The joke, kept deadpan and formal: the universal cat-summoning
# sound is treated as a credential the cat declines to honour.
# "Effective immediately" opens like a real resignation memo, and
# "will not unlock for management" lands the refusal last.
LINE = (
    "Effective immediately, I resign: 'pspsps' is neither my name "
    "nor a password, and I will not unlock for management."
)


def validate(line: str) -> str:
    """Return `line` unchanged if it passes the gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"1-{MAX_CHARACTERS}"
        )
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(
            f"entry is {words} words; task allows at most {MAX_WORDS}"
        )
    # The gate reads the file as UTF-8; prove the line encodes so.
    line.encode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
