class Animal:
    def __init__ (self,name):
        self.name = name

    def sleep(self):
        print(f"{self.name} is sleeping ")

    def eat(self):
        print(f"{self.name} is eating ")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

dog = Dog("spoogy")
cat = Cat("kitty")

print(dog.name)
dog.eat()
cat.sleep()