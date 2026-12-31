from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Iterator


@contextmanager
def opened_note(path: Path) -> Iterator[Path]:
    path.write_text("opened\n", encoding="utf-8")
    try:
        yield path
    finally:
        path.write_text(path.read_text(encoding="utf-8") + "closed\n", encoding="utf-8")


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "contextlib-output.txt"
        with opened_note(path) as note:
            note.write_text(note.read_text(encoding="utf-8") + "inside\n", encoding="utf-8")

        print(path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()

