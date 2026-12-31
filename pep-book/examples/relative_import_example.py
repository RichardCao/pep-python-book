import subprocess
import sys
from pathlib import Path


def main() -> None:
    examples_dir = Path(__file__).resolve().parent
    for args in [["pep_328_demo/app.py"], ["-m", "pep_328_demo.app"]]:
        result = subprocess.run([sys.executable, "-E", *args], cwd=examples_dir,
                                text=True, capture_output=True, timeout=5)
        print(result.stdout.strip())
        if args[0] == "-m":
            result.check_returncode()
        else:
            assert result.returncode and "ImportError" in result.stderr
            print(result.stderr.splitlines()[-1])


if __name__ == "__main__":
    main()
