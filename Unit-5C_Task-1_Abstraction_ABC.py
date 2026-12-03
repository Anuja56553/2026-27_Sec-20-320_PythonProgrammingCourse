from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        print("Area of Rectangle:", l * b)

obj = Rectangle()
obj.area()