# Membership operators = used to test whether a
#           value or variable is found in sequence
#           (string, list, tuple, set, or dictionary)
#           1. in
#           2. not in 

# secret = "APPLE"

# guess = input("Enter a letter to guess our secret word: ")

# if guess not in secret:
#     print(f"your guess is wrong")
# else:
#     print(f"you guess is correct {guess}")

fruits = ("apple","mango","orange")

guess = input("enter the fruit: ")

if guess in fruits:
    print(f"you guess is correct {guess}")
else:
    print(f"your guess is wrong")
