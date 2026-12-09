"""The One-Sentence Debugging Rule: when a bug only reproduces on one
machine, diff the environment before the code — same binary, different
config, different program."""

import os
import sys
from pathlib import Path

ENTRY_TEXT = "When a bug only reproduces on one machine, diff the environment before the code: same binary, different config, different program."


def resolve_output_path():
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)

    script_path = Path(__file__).resolve()
    for arg in sys.argv[1:]:
        candidate = Path(arg)
        try:
            if candidate.resolve() == script_path:
                continue
        except Exception:
            pass
        if candidate.is_dir():
            return candidate / "entry.txt"
        return candidate

    return Path("/output/entry.txt")


def main():
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
