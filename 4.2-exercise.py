# calculate the area of a circle
# formula - pi*r²
import math 

rad = float(input("Radius of circle: "))
area = math.pi * pow(rad,2)
print(f"Area of circle is: {round(area,2)}")