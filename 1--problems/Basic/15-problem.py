# Write a Python program to test whether a number is
# within 100 of 1000 or 2000.


def near_thousand(n):
    return (abs(1000 - n) <= 100) or (abs(2000 - n) <= 100)


def range_of_number():

    is_running = True

    while is_running:
        user_input = float(input("Enter number to see range: "))

        if near_thousand(user_input):
            print("---------------------------------------------")
            print(f"{user_input} is within 100 of 1000 or 2000")
            print("---------------------------------------------")
        else:
            print("---------------------------------------------")
            print(f"{user_input} is NOT within 100 of 1000 or 2000")
            print("---------------------------------------------")

        is_exit = input("Do you want to continue? (y/n): ").lower()

        if is_exit == "y":
            continue
        elif is_exit == "n":
            is_running = False
        else:
            print("Invalid exit input!!!")


range_of_number()
