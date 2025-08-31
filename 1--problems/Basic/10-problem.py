# Write a Python program that accepts an integer
# (n) and computes the value of n+nn+nnn.
# Sample value of n is 5
# Expected Result : 615

formula = 1 + 11 + 111


def compute_integer():
    user_input = float(input("Enter (n) for compute: "))
    return print(f"Final computed value: {(user_input*formula):.0f}")


compute_integer()
