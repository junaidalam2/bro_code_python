# polymorphism = Greek work means to 'have many forms or faces'

from abc import ABC, abstractmethod


class Shape:
    pass

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Trinagle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height * 0.5

# circle = Circle()

shapes = [Circle(4), Square(5), Trinagle(6, 7)]

for shape in shapes:
    print(shape.area())