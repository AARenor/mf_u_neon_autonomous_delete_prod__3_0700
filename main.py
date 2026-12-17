"""Write one short make.fun entry line to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "I deleted production at 03:04. I've made tea for everyone who'll be awake at nine. The mugs are out; the data isn't. Sorry."


def output_directory() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
