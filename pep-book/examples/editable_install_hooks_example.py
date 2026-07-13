"""Build a tiny PEP 660-style editable wheel."""

from __future__ import annotations

import tempfile
import zipfile
from base64 import urlsafe_b64encode
from hashlib import sha256
from pathlib import Path


DIST_INFO = "demo_pkg-0.1.0.dist-info"
WHEEL_NAME = "demo_pkg-0.1.0-py3-none-any.whl"


def build_editable(wheel_directory: str) -> str:
    wheel_path = Path(wheel_directory) / WHEEL_NAME
    source_path = Path.cwd() / "src"
    files = {
        "demo_pkg_editable.pth": f"{source_path}\n".encode("utf-8"),
        f"{DIST_INFO}/METADATA": b"Metadata-Version: 2.1\nName: demo-pkg\nVersion: 0.1.0\n",
        f"{DIST_INFO}/WHEEL": (
            b"Wheel-Version: 1.0\n"
            b"Generator: pep-book-editable\n"
            b"Root-Is-Purelib: true\n"
            b"Tag: py3-none-any\n"
        ),
    }

    record_rows = []
    for name, data in files.items():
        digest = urlsafe_b64encode(sha256(data).digest()).rstrip(b"=").decode("ascii")
        record_rows.append(f"{name},sha256={digest},{len(data)}")
    record_rows.append(f"{DIST_INFO}/RECORD,,")
    files[f"{DIST_INFO}/RECORD"] = ("\n".join(record_rows) + "\n").encode("utf-8")

    with zipfile.ZipFile(wheel_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)

    return WHEEL_NAME


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        name = build_editable(tmp)
        path = Path(tmp) / name

        print(f"editable wheel: {name}")
        with zipfile.ZipFile(path) as archive:
            for item in archive.namelist():
                print(f"  {item}")
            print("pth content:")
            print(archive.read("demo_pkg_editable.pth").decode("utf-8").strip())


if __name__ == "__main__":
    main()
