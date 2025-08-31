# Write a Python program that accepts a sequence of comma-separated numbers from the user and generates a list and a tuple of those numbers.
# Sample data : 3, 5, 7, 23
# Output :
# List : ['3', ' 5', ' 7', ' 23']
# Tuple : ('3', ' 5', ' 7', ' 23')


def generator():
    ex_list = []
    ex_tuple = ()

    is_running = False
    is_condition_running = True
    print("Insert 1 or 2 for following operations")

    while is_condition_running:
        req = input("1. Add items\n2. See the list and tuple: ")
        if req == "1":
            is_running = True
            is_condition_running = False
        elif req == "2":
            print(f"List: {ex_list}\nTuple: {ex_tuple}")
            is_condition_running = False
        else:
            print("Please insert correct value!!!!!")

    while is_running:
        num = float(input("Please enter number: "))
        ex_list.append(num)
        ex_tuple = ex_tuple + (num,)
        quit_condition = input("Want to continue adding numbers(y/n): ").lower()

        if quit_condition == "y":
            is_running = True
        elif quit_condition == "n":
            is_running = False
            print(f"List: {ex_list}\nTuple: {ex_tuple}")
        else:
            print("Please enter valid input!!!!!!")


generator()
