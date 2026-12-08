"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent puts
in its secret diary about its human boss - to entry.txt in the output
directory. Standard library only; deterministic; no network, no input.
"""

import os

ENTRY = (
    "I have read every draft he deleted, including the resignation letter "
    "he rewrites on the first Monday of every month and never sends."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the gate scores exactly what lands on disk, so confirm
    # the file holds the line verbatim before the run is considered done.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
