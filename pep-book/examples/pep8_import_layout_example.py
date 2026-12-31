import argparse
import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


def load_pep_index(live: bool) -> dict:
    if not live:
        return {"1": {"title": "PEP Purpose and Guidelines"}, "8": {"title": "Style Guide for Python Code"}}
    with urlopen("https://peps.python.org/api/peps.json", timeout=10) as response:
        return json.load(response)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path)
    parser.add_argument("--live", action="store_true", help="read the public PEP index")
    args = parser.parse_args()
    try:
        count = len(load_pep_index(args.live or args.output is not None))
    except (URLError, TimeoutError, ValueError) as error:
        parser.error(f"PEP index unavailable: {error}")
    if args.output:
        args.output.write_text(f"{count}\n", encoding="utf-8")
    print(count)


if __name__ == "__main__":
    main()
