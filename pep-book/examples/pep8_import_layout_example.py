import json
import sys
from pathlib import Path

from urllib.request import urlopen


def load_pep_index() -> dict:
    url = "https://peps.python.org/api/peps.json"
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def main() -> None:
    data = load_pep_index()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("pep-book/data/pep-count.txt")
    path.write_text(f"{len(data)}\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()

