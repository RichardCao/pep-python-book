import warnings


def old_reader() -> str:
    warnings.warn(
        "old_reader() is deprecated; use read_pep_card() instead",
        DeprecationWarning,
        stacklevel=2,
    )
    return "old format"


def read_pep_card() -> str:
    return "new format"


def main() -> None:
    warnings.simplefilter("default", DeprecationWarning)
    print(old_reader())
    print(read_pep_card())


if __name__ == "__main__":
    main()

