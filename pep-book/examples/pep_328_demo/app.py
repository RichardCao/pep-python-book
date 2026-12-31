import sys


if __name__ == "__main__":
    print(__name__, __package__, sys.path[0])

from .helpers import format_title


def main() -> None:
    print(format_title(328, "absolute and relative imports"))


if __name__ == "__main__":
    main()

