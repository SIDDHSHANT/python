class prey:
    def flee(self):
        print("This animal is fleeing")
class predator:
    def hunt(self):
        print("This animal is hunting")
class Rabbit(prey):
    pass
class Hwak(predator):
    pass
class Fish(prey,predator):
    pass


rabbit = Rabbit()
hwak = Hwak()
fish = Fish()

rabbit.flee()
#rabbit.hunt()   rabbit has no attribute of hunt

hwak.hunt()

fish.flee()
