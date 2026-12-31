from pathlib import Path
from tempfile import TemporaryDirectory


class ManagedTextFile:
    def __init__(self, path: Path):
        self.path = path
        self.file = None

    def __enter__(self):
        self.file = self.path.open("w", encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc, traceback):
        if self.file is not None:
            self.file.close()
        return False


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "context-output.txt"
        with ManagedTextFile(path) as file:
            file.write("PEP 343 introduced the with statement.\n")

        print(path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()

