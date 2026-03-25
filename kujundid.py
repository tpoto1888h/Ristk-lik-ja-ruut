class Rectangle:
    def __init__ (self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        area = self.width * self.height
        return area
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        self.width = value

    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        self.height = value

    def __str__(self):
        return f"Width: {self.width}, Height: {self.height}"


class Square:
    def __init__ (self, size):
        self.size = size
        
    @Rectangle.width.setter
    def width(self, value):
        self.width = value
        self.height = value

    @Rectangle.height.setter
    def height(self, value):
        self.height = value
        self.width = value

    def use_shape(self, shape):
        w = shape.width
        shape.height = 10
        expected_area = w * 10
        print(f"Expected area: {expected_area}, actual_area: {shape.area}")