import os
import sys
from pathlib import Path

TEXT = "Tuna, microwave rice, mayo, soy sauce and sweetcorn, soft and warm. Five minutes. Underneath: crushed cheese crackers nobody finds until the last spoonful."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
