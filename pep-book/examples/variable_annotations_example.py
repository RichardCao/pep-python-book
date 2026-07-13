from typing import ClassVar, get_type_hints


module_count: int = 3
module_name: str


class Starship:
    captain: str
    damage: int = 0
    stats: ClassVar[dict[str, int]] = {}

    def __init__(self, captain: str) -> None:
        self.captain = captain


def local_annotation() -> str:
    value: int
    try:
        return str(value)
    except UnboundLocalError:
        return "unbound local"


def main() -> None:
    print(__annotations__)
    print(get_type_hints(Starship))
    print(local_annotation())


if __name__ == "__main__":
    main()

