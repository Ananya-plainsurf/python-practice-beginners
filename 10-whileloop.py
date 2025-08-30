# while loop = executes some code WHILE some condition remains true

# name = input("Enter your name: ")

# while(len(name) == 0):
#     print("You didn't enter your name!")
#     name = input("Re-enter your name: ")
# else:
#     print(f"Hello {name.capitalize()}!")

# Enter your name: 
# You didn't enter your name!
# Re-enter your name: ananya
# Hello Ananya!

# age = int(input("Enter your age: "))

# while (age < 0):
#     print("Age can't be negative!")
#     age = int(input("Re-enter your age: "))
# print(f"Your age is {age}, you are an {'ADULT' if (age >= 18) else 'MINOR'}")

# check if the number is in the range of 1-10

num = float(input("Enter a number in the num of 1-10: "))

while(num > 10 or num < 1):
    print(f"{num} is out of bound!")
    num = float(input("Enter a number in the num of 1-10: "))
print(f"{num} is in bound")

# Enter a number in the num of 1-10: 956
# 956.0 is out of bound!
# Enter a number in the num of 1-10: 456213.32
# 456213.32 is out of bound!
# Enter a number in the num of 1-10: 4.3564
# 4.3564 is in bound