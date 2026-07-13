import importlib
import sys
import tempfile
from pathlib import Path


def write_module(root: Path, name: str, value: str) -> None:
    package_dir = root / "acme" / "plugins"
    package_dir.mkdir(parents=True)
    (package_dir / f"{name}.py").write_text(f'NAME = "{value}"\n', encoding="utf-8")


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        project1 = base / "project1"
        project2 = base / "project2"
        write_module(project1, "alpha", "alpha")
        write_module(project2, "beta", "beta")

        sys.path[:0] = [str(project1), str(project2)]
        try:
            alpha = importlib.import_module("acme.plugins.alpha")
            beta = importlib.import_module("acme.plugins.beta")
            plugins = importlib.import_module("acme.plugins")
            print(alpha.NAME, beta.NAME)
            print("portions", len(list(plugins.__path__)))
            print("__file__", getattr(plugins, "__file__", None))
        finally:
            sys.path = [p for p in sys.path if p not in {str(project1), str(project2)}]
            for name in list(sys.modules):
                if name == "acme" or name.startswith("acme."):
                    sys.modules.pop(name, None)


if __name__ == "__main__":
    main()

