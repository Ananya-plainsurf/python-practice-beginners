# Write a Python program that accepts a filename from the user
# and prints the extension of the file.
# Sample filename : abc.java
# Output : java


def extract_filename():
    user_input = input("enter file name: ")
    filename_split = user_input.split(".")
    return print(f"Extension of given file name: {filename_split[1]}")


extract_filename()
