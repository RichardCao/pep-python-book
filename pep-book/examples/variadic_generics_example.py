from typing import Generic, TypeVarTuple, Unpack, get_args, get_origin


Shape = TypeVarTuple("Shape")


class Array(Generic[Unpack[Shape]]):
    pass


def main() -> None:
    vector = Array[int]
    matrix = Array[int, int]
    tensor = Array[int, int, int]

    for alias in (vector, matrix, tensor):
        origin = get_origin(alias)
        assert origin is Array
        print(origin.__name__, len(get_args(alias)), get_args(alias))


if __name__ == "__main__":
    main()

