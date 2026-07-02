#This is the example of magic method in python
class Sportscar:
    def __init__(self,name,category,colour,topspeed,country):
        self.name =name
        self.category = category
        self.colour = colour
        self.topspeed = topspeed
        self.country = country

    def __str__(self):
        return f"{self.name} from {self.country}"
    
    def __eq__(self,others):
        return self.topspeed == others.topspeed
    
    def __lt__(self,other):
            return self.topspeed < other.topspeed
    
    def __gt__(self,other):
         return self.topspeed > other.topspeed
    
    def __add__(self,other):
         return self.topspeed + other.topspeed
    
    def __contains__(self,keyword):
         return keyword in self.name or self.country or self.colour
    
    def __getitem__(self,key):
         if key == "name":
              return self.name
         elif key == "country":
              return self.country
         elif key == "topspeed":
              return self.topspeed
         elif key == "colour":
              return self.colour
         else :
              return f"The searh was not found"

    


car1 = Sportscar("BMW","Sport Sedan","Black",305,"Germany")
car2 = Sportscar("Bugatti","Hypercar","Black",420,"France")
car3 = Sportscar("Lamborgini","Spercar","Yellow",350,"Italy")
car4 = Sportscar("Toyata","SUV","White",190,"Japan")

print(car1)
print(car2)
print(car3)
print(car4)
print(" ")
print(car1==car2)
print(" ")
print(car1<car2)
print(" ")
print(car1>car2)
print(" ")
print(car1+ car2)
print(" ")
print("W" in car1)
print(car1['country'])


