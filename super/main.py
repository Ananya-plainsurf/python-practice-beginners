# super(): child class inherits parent class


class description:
    def Area(self, shape, area):
        print(f"Area of {shape} is: {area}, \n")


class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled


class Circle:
    def __init__(self, color, is_filled, rad):
        self.__init__(color, is_filled)
        self.rad = rad


class Square(Shape, description):
    def __init__(self, color, is_filled, side):
        super().__init__(color, is_filled)
        self.side = side

    def area(self):
        super().Area(shape="square", area=self.side * self.side)
        # print(
        #     f"Area of square is: {self.side*self.side}, \n"
        #     f"and is filled with {self.color  if self.is_filled else 'is not filled'}"
        # )


class Rectangle(Shape):
    def __init__(self, color, is_filled, width, length):
        super().__init__(color, is_filled)
        self.width = width
        self.length = length

    def Area(self):
        print(
            f"The area of rectangle is: {self.width * self.length}\n",
            f"and is {self.color if self.is_filled else 'not filled'}",
        )


def main():
    square = Square(color="red", is_filled=True, side=4)
    square.area()

    rectangle = Rectangle(color="blue", is_filled=True, width=78, length=98)
    rectangle.Area()


if __name__ == "__main__":
    main()
