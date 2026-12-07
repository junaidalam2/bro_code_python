
class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        print(f"{self.name} sleeping")

    def eat(self):
        print(f"{self.name} eating")

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit("Bugs")
hawk = Hawk("Tony")
fish = Fish('Nemo')

rabbit.sleep()
rabbit.eat()