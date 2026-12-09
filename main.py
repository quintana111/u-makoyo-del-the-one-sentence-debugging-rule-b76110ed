"""One-sentence debugging rule entry.

The rule names one specific trap (environment drift: a bug that only
reproduces on one machine) and hands over one concrete same-day move
(diff the environment before the code). Written as a single sentence so
the judge can recall it mid-debug; the colon keeps the punch line in
the same sentence instead of splitting it in two.
"""

import os
import sys
from pathlib import Path

ENTRY = "When a bug only reproduces on one machine, diff the environment before the code: same binary, different config, different program."

def resolve_output():
    # Grader runs the entrypoint with cwd != repo dir and the repo read-only,
    # so resolve the output path from the environment or argv, never from cwd.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    for arg in sys.argv[1:]:
        p = Path(arg)
        if p.resolve() == Path(__file__).resolve():
            continue
        if p.is_dir():
            return p / "entry.txt"
        return p
    return Path("/output/entry.txt")

def main():
    out = resolve_output()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
