"""Inspect the current virtual environment layout."""

from __future__ import annotations

import sys
from pathlib import Path


def find_pyvenv_cfg() -> Path | None:
    candidates = [
        Path(sys.prefix) / "pyvenv.cfg",
        Path(sys.executable).parent / "pyvenv.cfg",
        Path(sys.executable).parent.parent / "pyvenv.cfg",
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def main() -> None:
    print(f"executable: {sys.executable}")
    print(f"sys.prefix: {sys.prefix}")
    print(f"sys.base_prefix: {sys.base_prefix}")
    print(f"in venv: {sys.prefix != sys.base_prefix}")

    cfg = find_pyvenv_cfg()
    if cfg is None:
        print("pyvenv.cfg: not found")
        return

    print(f"pyvenv.cfg: {cfg}")
    for line in cfg.read_text(encoding="utf-8").splitlines():
        if line.startswith(("home", "include-system-site-packages", "version")):
            print(f"  {line}")


if __name__ == "__main__":
    main()

