# @property = Decorator used to define a method as a property (it can be accessed like an attribute)
# benefit: Add additional logic when read, write or delete attributes
# Gives you getter, setter, and deleter method
#


class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @property
    def height(self):
        return f"{self._height:.1f}cm"

    @width.setter
    def width(self, new_width):
        if new_width <= 0:
            return print("Width must be greater then 0")
        else:
            self._width = new_width

    @height.setter
    def height(self, new_height):
        if new_height <= 0:
            return print("Height must be greater then 0")
        else:
            self._height = new_height

    @width.deleter
    def width(self):
        del self._width
        return print("Width delete successfully")

    @height.deleter
    def height(self):
        del self._height
        return print("height delete successfully")


rectangle = Rectangle(2, 5)

print(rectangle.width)
print(rectangle.height)
rectangle.width = 9
rectangle.height = 10

print(rectangle.width)
print(rectangle.height)

del rectangle.width
del rectangle.height

# print(rectangle.width)
# print(rectangle.height)
