# Write a Python program that returns a string that is
# n (non-negative integer) copies of a given string.
# Input: "Hi", n = 3

# Output: "HiHiHi"

# Input: "Python", n = 0

# Output: "" (empty string, since repeated 0 times).


def give_output():
    is_running = True

    while is_running:

        try:
            user_input = input("Enter a String: ")
            n = int(input("Enter a non-negative number: "))
            sum = ""
            if user_input and n:
                for x in range(0, n):
                    sum += user_input
            print("Output: " + sum)
        except TypeError:
            print("This type is forbidden!!!")
        except ValueError:
            print("This type is forbidden!!!")

        is_exit = input("Do you want to continue? (y/n): ").lower()
        if is_exit == "n":
            is_running = False
        elif is_exit == "y":
            continue
        else:
            print("Please enter valid input!!!!")


give_output()
