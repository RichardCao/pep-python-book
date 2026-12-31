import subprocess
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

        probe = """
import sys
from importlib.util import find_spec
sys.path[:0] = sys.argv[1:]
import acme.plugins
print("file", hasattr(acme, "__file__"), getattr(acme, "__file__", None))
print("portions", len(acme.plugins.__path__))
for name in ("alpha", "beta"):
    print(name, find_spec("acme.plugins." + name) is not None)
"""
        for regular in (False, True):
            if regular:
                (project1 / "acme" / "__init__.py").touch()
            for paths in [(project1, project2), (project2, project1)]:
                print("regular", regular, "first", paths[0].name, flush=True)
                subprocess.run([sys.executable, "-I", "-S", "-c", probe, *paths],
                               check=True, timeout=4)


if __name__ == "__main__":
    main()

