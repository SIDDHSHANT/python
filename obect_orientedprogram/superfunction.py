class Shape:
    def __init__(self,colour,is_filled):
        self.colour = colour
        self.is_filled = is_filled

    def describe(self):
        print(f"It is {self.colour} and {'filled' if self.is_filled==True else 'not filled'}")

class Circle(Shape):

    def __init__(self,colour,is_filled,radious):
        super().__init__(colour,is_filled)
        self.radious = radious  
    def describe(self):
        print(f"The area of the circle is {3.14* (self.radious) **2} cm^2")
        super().describe()

class Square(Shape):
    def __init__(self,colour,is_filled,width):
        super().__init__(colour,is_filled)
        self.width = width

    def describe(self):
        print(f"The area of the square is {self.width **2} cm^2")
        super().describe() 


class Triangle(Shape): 
    def __init__(self,height,colour,is_filled,width):
        self.height = height
        self.width = width
        super().__init__(colour,is_filled)

    def describe(self):
        print(f"The area of triangle is {self.width * self.height /2 } cm^2")
        super().describe()    

circle = Circle(colour="red",is_filled=True,radious=5)
square = Square(colour="Green",is_filled=True,width=4)
triangle = Triangle(height=6,colour="Yellow",is_filled=False,width=5)

print(triangle.colour)
print(square.is_filled)
circle.describe()
square.describe()
triangle.describe()