from typing import Optional, Union


def accepts_number_or_text(value: int | str) -> str:
    return str(value)


def main() -> None:
    union = int | str
    print(union == Union[int, str])
    print((int | None) == Optional[int])
    print(isinstance("pep", int | str))

    try:
        isinstance(["pep"], int | list[str])
    except TypeError as exc:
        print(type(exc).__name__)

    print(accepts_number_or_text(604))


if __name__ == "__main__":
    main()

