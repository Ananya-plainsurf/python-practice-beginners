# polymorphism = have many forms or faces
# 2 ways to achieve polymorphism
# 1. Inheritance
# 2. Duck typing

# polymorphism using INHERITANCE

from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return print(f"Area of circle is: {3.14 * self.radius ** 2}cm²")


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return print(f"Area of Square is: {self.side * self.side}cm²")


class Rectangle(Shape):
    def __init__(self, length, height):
        self.length = length
        self.height = height

    def area(self):
        return print(f"Area of Rectangle is: {self.length * self.height}cm²")


class Pizza(Circle):
    def __init__(self, pizza_type, radius):
        super().__init__(radius)
        self.pizza_type = pizza_type


# class Triangle(Shape):
#     def area(self):
#         pass
# why we use "@abstractmethod"
# Forcing child classes to implement a method

# When you define a method as @abstractmethod, Python ensures that any class inheriting from that abstract class must override and implement that method.

# If they don’t, you cannot create objects of that subclass — Python will throw an error.


# t = Triangle()

shapes = [Circle(10), Square(4), Rectangle(3, 5), Pizza("cheese", 15)]

for shape in shapes:
    shape.area()


# Duck typing = Another way to achieve polymorphism besides inheritance
# object must have the minimum necessary attributes/methods
# "If it looks like a duck and quacks like a duck, it must be a duck"


class Animal:
    alive = True


class Dog(Animal):
    def speak(self):
        return print("WOOF!")


class Cat(Animal):
    def speak(self):
        return print("MEOW!")


class Car:
    alive = False

    def speak(self):
        return print("HONK!")


animals = [Dog(), Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive)
