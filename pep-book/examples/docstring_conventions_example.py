class PepCard:
    """Store a compact reading card for one PEP."""

    def __init__(self, number: int, title: str, status: str) -> None:
        self.number = number
        self.title = title
        self.status = status

    def label(self) -> str:
        """Return the display label used in article drafts."""
        return f"PEP {self.number}: {self.title} [{self.status}]"


def main() -> None:
    card = PepCard(257, "Docstring Conventions", "Active")
    print(card.__doc__)
    print(PepCard.label.__doc__)
    print(card.label())


if __name__ == "__main__":
    main()

