# multiple-inheritance => allows a class to inherit from multiple class
# c(A,B)


class Animal:
    def __init__(self, name="Unknown"):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Prey(Animal):
    def flee(self):
        print(f"{self.name} This animal is fleeing")


class Predator:
    def hunt(self):
        print("This animal is hunting")


class Rabbit(Prey):
    pass


class Hawk(Predator):
    pass


class Fish(Predator, Prey):
    pass


def main():
    rabbit = Rabbit()
    hawk = Hawk()
    fish = Fish("Nemo")

    # rabbit.flee()
    # rabbit.hunt()
    # hawk.flee()
    # hawk.hunt()
    # fish.flee()
    # fish.hunt()
    fish.sleep()
    rabbit.flee()


if __name__ == "__main__":
    main()
