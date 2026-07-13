from typing import Self


class Shape:
    def __init__(self, scale: float = 1.0) -> None:
        self.scale = scale

    def set_scale(self, scale: float) -> Self:
        self.scale = scale
        return self

    @classmethod
    def from_config(cls, config: dict[str, float]) -> Self:
        return cls(config["scale"])


class Circle(Shape):
    def set_radius(self, radius: float) -> Self:
        self.radius = radius
        return self


def main() -> None:
    circle = Circle.from_config({"scale": 2.0}).set_radius(4.0).set_scale(3.0)
    print(type(circle).__name__)
    print(circle.scale)
    print(circle.radius)
    print(Shape.set_scale.__annotations__)


if __name__ == "__main__":
    main()

