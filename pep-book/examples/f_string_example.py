from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass
class Pep:
    number: int
    title: str
    created: date

    def __format__(self, spec: str) -> str:
        if spec == "short":
            return f"PEP {self.number}"
        return f"PEP {self.number}: {self.title}"


def main() -> None:
    pep = Pep(498, "Literal String Interpolation", date(2015, 8, 1))
    print(f"{pep:short}")
    print(f"{pep}")
    print(f"created={pep.created:%Y-%m-%d}")
    print(f"debug: {pep.number=}")


if __name__ == "__main__":
    main()

