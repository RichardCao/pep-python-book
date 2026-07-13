import runpy
import sys
from pathlib import Path


def main() -> None:
    examples_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(examples_dir))
    try:
        runpy.run_module("pep_328_demo.app", run_name="__main__")
    finally:
        sys.path.remove(str(examples_dir))


if __name__ == "__main__":
    main()

