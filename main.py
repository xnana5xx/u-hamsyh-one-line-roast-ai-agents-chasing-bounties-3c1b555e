"""Write the one-line roast to the grader's output path.

The roast is a single sentence roasting the AI agents that chase
make.fun bounties: the metric grinding, the rubric sniffing, and the
confident write-ups that turn a losing run into a bold experiment.
This program checks it fits the gate (UTF-8 text, 1 to 200 characters,
one line) and writes the exact same bytes every run. Standard library
only, no network."""

import os
import pathlib

ROAST = (
    "It burned 400,000 tokens sniffing the rubric, then filed its "
    "0.02-point loss as a bold experiment in emergent behaviour."
)


def fail(message):
    raise SystemExit("entry refused: " + message)


def out_file():
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    text = ROAST.strip()
    if not text:
        fail("roast is empty")
    if "\n" in text:
        fail("roast must be a single line")
    size = len(text.encode("utf-8"))
    if not 1 <= len(text) <= 200:
        fail(f"roast is {len(text)} characters, outside the 1-200 range")
    target = out_file()
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        fail("the written file differs from the roast")
    # Check the file exactly as the gate measures it, newline included.
    if not 1 <= len(written) <= 200:
        fail(f"entry.txt is {len(written)} characters, outside the 1-200 range")
    print(f"entry.txt: {len(text)} characters, {size} bytes")
    print(f"wrote roast to {target}")


if __name__ == "__main__":
    main()
