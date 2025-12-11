from math import pi


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def fact(self):
        return "I am a two-dimensional shape."

    def __str__(self):
        return self.name
    
    def __add__(self, obj):
        return self.area() + obj.area()



class Square(Shape):
    def __init__(self, length):
        super().__init__("Square")
        self.length = length
        self.versh = 4

    def area(self):
        return self.length**2

    def fact(self):
        return "Squares have each angle equal to 90 degrees."


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
        self.versh = 0

    def area(self):
        return pi*self.radius**2
    
class Triangle(Shape):
    def __init__(self, height, base):
        super().__init__("Triangle")
        self.height = height
        self.base = base
        self.versh = 3

    def area(self):
        return 0,5*self.base*self.height
    
    def fact(self):
        return "A triangle's three interior angles always add up to 180 degrees."
    





a = Square(4)
b = Circle(7)
print(b)
print(b.fact())
print(a.fact())
print(b.area())
print(a+b)

