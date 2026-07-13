from types import GenericAlias


def main() -> None:
    alias = list[str]
    print(isinstance(alias, GenericAlias))
    print(alias.__origin__)
    print(alias.__args__)

    try:
        isinstance(["pep"], list[str])
    except TypeError as exc:
        print(type(exc).__name__)


if __name__ == "__main__":
    main()

