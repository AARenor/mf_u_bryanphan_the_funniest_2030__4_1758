"""Write one short make.fun entry line to the output directory."""

import os
import sys
from pathlib import Path

TEXT = (
    "In 2030 my nephew's bedroom wall is one big screen, "
    "and he still tapes his drawings over the parts he doesn't like."
)


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
