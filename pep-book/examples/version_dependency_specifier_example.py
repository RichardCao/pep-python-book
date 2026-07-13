"""Parse PEP 440 versions and PEP 508 requirements with packaging."""

from __future__ import annotations

from packaging.markers import default_environment
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.version import Version


def show_versions() -> None:
    versions = [Version(v) for v in ["1.2", "1.10", "1.2rc1", "1.2.post1"]]
    print("PEP 440 ordering:")
    for version in sorted(versions):
        print(f"  {version}")


def show_specifier() -> None:
    spec = SpecifierSet(">=1.2,<2")
    candidates = ["1.1", "1.2", "1.8", "2.0"]
    print("\nSpecifier >=1.2,<2:")
    for candidate in candidates:
        print(f"  {candidate}: {Version(candidate) in spec}")


def show_requirement() -> None:
    req = Requirement('requests[security]>=2.31; python_version >= "3.11"')
    env = default_environment()

    print("\nPEP 508 requirement:")
    print(f"  name: {req.name}")
    print(f"  extras: {sorted(req.extras)}")
    print(f"  specifier: {req.specifier}")
    print(f"  marker: {req.marker}")
    print(f"  marker result: {req.marker.evaluate(env) if req.marker else True}")


def main() -> None:
    show_versions()
    show_specifier()
    show_requirement()


if __name__ == "__main__":
    main()

