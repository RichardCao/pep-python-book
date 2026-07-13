"""Inspect a PEP 517/518 build-system table."""

from __future__ import annotations

import tomllib


PYPROJECT = b"""
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"
"""


def main() -> None:
    data = tomllib.loads(PYPROJECT.decode("utf-8"))
    build_system = data["build-system"]

    print("build-system requires:")
    for requirement in build_system["requires"]:
        print(f"  {requirement}")

    backend = build_system.get("build-backend", "setuptools.build_meta:__legacy__")
    module, _, obj = backend.partition(":")
    print(f"backend module: {module}")
    print(f"backend object: {obj or '<module>'}")


if __name__ == "__main__":
    main()

