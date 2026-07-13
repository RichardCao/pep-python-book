import sys


EXAMPLE = r'''
def main() -> None:
    try:
        raise ExceptionGroup(
            "batch failed",
            [
                ValueError("bad value"),
                TypeError("bad type"),
                ValueError("missing field"),
            ],
        )
    except* ValueError as group:
        print("value errors:", len(group.exceptions))
    except* TypeError as group:
        print("type errors:", len(group.exceptions))


main()
'''


def main() -> None:
    if sys.version_info < (3, 11):
        print("PEP 654 exception groups require Python 3.11 or newer.")
        print("Run this example with python3.11+ to execute except*.")
        return

    exec(EXAMPLE, {})


if __name__ == "__main__":
    main()

