"""Read PEP 621 project metadata from pyproject.toml text."""

from __future__ import annotations

import tomllib


PYPROJECT = b"""
[project]
name = "demo-pkg"
version = "0.1.0"
description = "A tiny demo package"
requires-python = ">=3.11"
dependencies = [
  "requests>=2.31,<3",
  "typing-extensions; python_version < '3.12'",
]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.5"]
docs = ["mkdocs>=1.6"]

[project.scripts]
demo = "demo_pkg.cli:main"
"""


def main() -> None:
    project = tomllib.loads(PYPROJECT.decode("utf-8"))["project"]

    print(f"name: {project['name']}")
    print(f"version: {project['version']}")
    print(f"requires-python: {project['requires-python']}")

    print("dependencies:")
    for dependency in project["dependencies"]:
        print(f"  {dependency}")

    print("optional dependencies:")
    for group, dependencies in project["optional-dependencies"].items():
        print(f"  {group}: {', '.join(dependencies)}")

    print("scripts:")
    for name, target in project["scripts"].items():
        print(f"  {name} -> {target}")


if __name__ == "__main__":
    main()

