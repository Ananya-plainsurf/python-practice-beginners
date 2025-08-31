# Write a Python program that calculates the area of a circle based on the radius entered by the user.
# Sample Output :
# r = 1.1
# Area = 3.8013271108436504


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return print(f"Area of Circle: {(3.14*self.radius**2):.2f}cm.sq")


def main():
    user_input = float(input("Enter the radius to calculate Area of circle:"))

    circle = Circle(user_input)
    circle.area()


if __name__ == "__main__":
    main()
