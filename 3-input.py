# input() - A function that prompts the user to enter data 
#     Returns the entered data in a string format 
#     this needs to be updates or type casted to other data type in order to do some other operation


name = input("What is your name? ")
age = int(input("How old are you? "))

print(f"Hi {name}")
print(f"you are {age} old")
print(f"you will be {age+1} old in coming August")