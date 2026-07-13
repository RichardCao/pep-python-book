from typing import TypedDict


class Movie(TypedDict):
    name: str
    year: int


class PartialMovie(TypedDict, total=False):
    name: str
    year: int


def describe(movie: Movie) -> str:
    return f"{movie['name']} ({movie['year']})"


def main() -> None:
    movie = Movie(name="Blade Runner", year=1982)
    partial = PartialMovie(year=2015)
    print(type(movie))
    print(Movie.__annotations__)
    print(describe(movie))
    print(partial)


if __name__ == "__main__":
    main()

