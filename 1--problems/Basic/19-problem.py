# Write a Python program that determines whether a given number (accepted from the user)
# is even or odd, and prints an appropriate message to the user.


def give_output():
    is_running = True
    try:
        while is_running:
            user_input = int(input("Enter user input: "))
            if user_input % 2 == 0:
                print(f"{user_input} is an even number!!")
            else:
                print(f"{user_input} is an odd number!!")

            is_exit = input("Do you want to continue? (y/n): ").lower()

            if is_exit == "y":
                continue
            elif is_exit == "n":
                is_running = False
            else:
                print("Please enter valid input!!!")
    except TypeError:
        print("This type is forbidden!!!")
    except ValueError:
        print("This type is forbidden!!!")


give_output()
