# Inheritance = Allows a class to inherit attributes and
# methods from another class helps with code reusability and
# extensibility
# class Child(parent)


class Animal:
    def __init__(self, name, is_alive):
        self.name = name
        self.is_alive = is_alive

    def eat(self):
        print(f"{self.name} is alive")

    def sleep(self):
        print(
            f"{self.name} is sleeping and is {'Alive' if (self.is_alive) else 'Dead'}"
        )


class Dog(Animal):
    def speak(self):
        print("Woof!")


class Cat(Animal):
    def speak(self):
        print("Meow!")


class Mouse(Animal):
    def speak(self):
        print("Squeak!")


def main():
    dog = Dog("John", True)
    cat = Cat("Bella", False)
    rat = Mouse("Jerry", True)

    dog.eat()
    dog.sleep()
    dog.speak()
    cat.eat()
    cat.sleep()
    cat.speak()
    rat.eat()
    rat.sleep()
    rat.speak()


if __name__ == "__main__":
    main()
