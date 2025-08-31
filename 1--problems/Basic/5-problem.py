# Write a Python program that accepts the user's first and last
# name and prints them in reverse order with a space
# between them.


def reverse_user_name():
    user_name = input("Please enter first name and last name: ")
    print(user_name[::-1])


reverse_user_name()
