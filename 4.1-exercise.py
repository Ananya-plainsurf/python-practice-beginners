# write a program where you need to find the circumference of a circle
# formula: 2* pi*r

import math

radius = int(input("please enter the radius of a circle: "))
circum = 2* math.pi* radius

print(f"Circumference of a circle is: {circum}")
print(f"Absolute value is: {abs(circum)}")
print(f"Round value is: {round(circum,2)}")