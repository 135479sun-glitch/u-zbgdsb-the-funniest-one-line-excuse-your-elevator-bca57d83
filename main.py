#!/usr/bin/env python3
"""The elevator explains itself, in exactly one line.

Stdlib only, offline, byte-identical on every run. The line is
first-person, names the floors it stopped between, the passenger
it is punishing, and the apology it demands before moving.
"""

import os
from pathlib import Path

CAP = 160

LINE = (
    "I stopped between 7 and 8 on purpose — Derek mashed both "
    "buttons and blamed me in the group chat, so he can apologize "
    "to the button before we move."
)


def check(candidate: str) -> None:
    """Refuse anything the brief would refuse."""
    if not 1 <= len(candidate) <= CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CAP}")
    if "\n" in candidate or candidate != candidate.strip():
        raise SystemExit("exactly one line, no padding")
    if candidate.startswith(('"', "'")):
        raise SystemExit("no quotation marks around the whole line")
    for needed in ("I stopped", "7 and 8", "Derek", "button"):
        if needed not in candidate:
            raise SystemExit(f"line is missing {needed!r}")


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then /output, then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    check(LINE)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(LINE.encode("utf-8"))  # no trailing newline
    os.chmod(target, 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CAP} chars]")


if __name__ == "__main__":
    main()
