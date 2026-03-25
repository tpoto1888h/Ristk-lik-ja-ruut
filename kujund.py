from abc import ABC, abstractmethod

class Shape(ABC):
    @property
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._height = value

    @property
    def area(self):
        return self.width * self.height

    def __str__(self):
        return f"Ristküliku laius: {self.width}, kõrgus: {self.height}"

class Square(Shape):
    def __init__(self, size):
        self._size = size

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        self._size = value

    @property
    def area(self):
        return self.size * self.size

    def __str__(self):
        return f"Ruudu suurus: {self.size}"

if __name__ == "__main__":
    r = Rectangle(2, 3)
    s = Square(5)

    print(r)
    print(s)

    print(f"Ristküliku pindala: {r.area}")
    print(f"Ruudu pindala: {s.area}")

    print("\nLoopige kujundeid läbi:")
    shapes = [r, s]
    for shape in shapes:
        print(f"{shape} pindala: {shape.area}")
