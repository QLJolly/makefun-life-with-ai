"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with AI assistants
to entry.txt in the output directory (OUTPUT_DIR, default /output).
The competition gate requires UTF-8 text of 1 to 140 characters,
not only white space.
"""

import os

LINE = (
    "I said 'hey, love' to my wife in the kitchen and three devices "
    "lit up — turns out I'm in a group chat with my own house."
)


def validate(line: str) -> str:
    """Check the line against the competition gate before writing it.

    The gate accepts UTF-8 text of 1 to 140 characters that is not
    only white space. The trailing newline written to the file also
    counts toward the character total, so the line itself must leave
    room for it. Returns the line unchanged when it passes.
    """
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) + 1 > 140:
        raise ValueError(
            f"entry line is {len(line)} characters; with the trailing "
            "newline it must fit the 140-character gate"
        )
    line.encode("utf-8")  # raises if the line is not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
