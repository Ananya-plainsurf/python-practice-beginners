# Write a Python program to calculate the sum of three given numbers.
# If the values are equal, return three times their sum.

# Input: a = 1, b = 2, c = 3
# → Sum = 1 + 2 + 3 = 6
# → Output: 6

# Input: a = 5, b = 5, c = 5
# → Sum = 5 + 5 + 5 = 15
# → Since they are equal → Output = 15 × 3 = 45


def calculate_sum():
    print("Please enter 3 numbers to get the sum!")
    is_running = True

    while is_running:
        a = int(input("Enter value for 'a': "))
        b = int(input("Enter value for 'b': "))
        c = int(input("Enter value for 'c': "))
        sum = a + b + c

        if a == b == c:
            print(
                f"as a = {a}, b = {b} and c = {c} are all equal sum is three times: {sum*3}"
            )
        else:
            print(f"Sum is: {sum}")

        print("========++++++========")
        is_exit = input("Do you want to continue? (y/n): ").lower()

        if is_exit == "y":
            continue
        elif is_exit == "n":
            is_running = False
        else:
            print("Please enter valid input!")


calculate_sum()

# O/P =>
# Please enter 3 numbers to get the sum!
# Enter value for 'a': 3
# Enter value for 'b': 6
# Enter value for 'c': 21
# Sum is: 30
# ========++++++========
# Do you want to continue? (y/n): y
# Enter value for 'a': 5
# Enter value for 'b': 5
# Enter value for 'c': 5
# as a = 5, b = 5 and c = 5 are all equal sum is three times: 45
# ========++++++========
# Do you want to continue? (y/n): n
