# Write a Python program to calculate the difference between a given number and 17.
#  If the number is greater than 17, return twice the absolute difference.
# 22-17 = 5
# 22 > 17 -> 5*2
# 14-17 = -3
#  14 < 17 -> abs(-3) = 3


def difference():
    user_input = int(input("Enter number: "))
    sum = user_input - 17
    if user_input > 17:
        return print(f"as {user_input} > 17 returning twice: {sum*2}")
    elif user_input <= 0:
        return print(f"{user_input} is not a valid input must be greater then 0")
    else:
        return print(f"as {user_input} < 17 returning absolute: {abs(sum)}")


difference()
