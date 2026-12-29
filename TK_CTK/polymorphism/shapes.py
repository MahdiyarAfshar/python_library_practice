from abc import ABC, abstractmethod
import math


class Shape(ABC):
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    @abstractmethod
    def area(self):
        raise NotImplementedError

    @abstractmethod
    def perimeter(self):
        raise NotImplementedError

    def move(self, dx: float, dy: float) -> tuple[float, float]:
        self.x += dx
        self.y += dy
        return self.x, self.y

    def summary(self):
        return (
            f"{self.__class__.__name__} at ({self.x:.2f}, {self.y:.2f}) | "
            f"area={self.area():.2f} | perimeter={self.perimeter():.2f}"
        )


class Circle(Shape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        super().__init__(x, y)
        self.radius = radius

    def area(self) -> float:
        return math.pi * (self.radius**2)

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        super().__init__(x, y)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)
