# Write a Python program to get a newly-generated string from a given
#  string where "Is" has been added to the front.
#  Return the string unchanged if the given string already begins with "Is".


def update_string():
    user_input = input("Enter string: ")

    if user_input.startswith("Is"):
        return print(user_input)
    else:
        return print("Is" + user_input)


update_string()
