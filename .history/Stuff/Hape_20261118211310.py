import math

class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement the area() method.")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Square(Rectangle):
    def __init__(self, side):
        # A square is a specialized rectangle with equal sides
        super().__init__(side, side)

# Example Usage
shapes = [
    Circle(5),
    Rectangle(4, 6),
    Square(3)
]

for shape in shapes:
    print(f"{shape.__class__.__name__} Area: {shape.area():.2f}")