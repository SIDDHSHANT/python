#polymorphism
from abc import ABC ,abstractmethod
class shape:
    @abstractmethod
    def area(self):
        pass

class Circle(shape):
    def __init__(self,radious):
        self.radious = radious
    def area(self):
        return 3.14*self.radious **2

class Square(shape):
    def __init__(self,side):
        self.side = side
    def area(self):
        return self.side**2

class Triangle(shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height
    def area(self):
        return (self.base) *(self.height) *0.5
    
class Pizza(Circle):
    
    def __init__(self,topping,radious):
        super().__init__(radious)
        self.topping = topping
        

shapes = [Circle(3),Square(2),Triangle(4,6),Pizza("pepperoni", 15)]
for element in shapes:
    print(element.area())



