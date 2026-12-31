"""Inspect PEP 668 externally managed environment markers."""

from __future__ import annotations

import configparser
import sys
import sysconfig
import tempfile
from pathlib import Path


def parse_marker(path: Path) -> str | None:
    parser = configparser.ConfigParser(interpolation=None)
    parser.read(path, encoding="utf-8")
    if not parser.has_section("externally-managed"):
        return None
    return parser.get("externally-managed", "Error", fallback=None)


def main() -> None:
    stdlib = sysconfig.get_path("stdlib", sysconfig.get_default_scheme())
    print(f"stdlib: {stdlib}")
    print(f"in venv: {sys.prefix != sys.base_prefix}")
    print(f"system marker path would be: {Path(stdlib) / 'EXTERNALLY-MANAGED'}")

    with tempfile.TemporaryDirectory() as tmp:
        marker = Path(tmp) / "EXTERNALLY-MANAGED"
        marker.write_text(
            "[externally-managed]\n"
            "Error=Use a virtual environment for project dependencies.\n",
            encoding="utf-8",
        )
        print(f"sample marker error: {parse_marker(marker)}")
        for in_venv in (False, True):
            print("in venv", in_venv, "blocked", not in_venv and marker.is_file())


if __name__ == "__main__":
    main()

