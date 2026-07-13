from __future__ import annotations


def normalize_pep(number: int, /, *, width: int = 4) -> str:
    return f"pep-{number:0{width}d}"


def main() -> None:
    print(normalize_pep(570))
    try:
        normalize_pep(number=570)
    except TypeError as exc:
        print(type(exc).__name__)


if __name__ == "__main__":
    main()

