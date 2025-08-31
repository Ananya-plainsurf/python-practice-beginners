# Write a Python program to get the volume of a
# sphere with radius six.
import math


def get_volume_of_sphere():
    result = (4 / 3) * math.pi * (6**3)
    return print(f"{result:.2f}")


get_volume_of_sphere()
