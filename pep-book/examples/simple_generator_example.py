from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator


@dataclass
class Node:
    label: str
    left: "Node | None" = None
    right: "Node | None" = None


def inorder(node: Node | None) -> Iterator[str]:
    if node is None:
        return

    yield from inorder(node.left)
    yield node.label
    yield from inorder(node.right)


def main() -> None:
    tree = Node("B", Node("A"), Node("D", Node("C"), Node("E")))
    print(" ".join(inorder(tree)))


if __name__ == "__main__":
    main()

