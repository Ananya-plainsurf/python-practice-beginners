# validate user input exercise
# 1. username is no more then 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

print("Please enter to validate below")
print("Rules: ")
print("1. username is no more then 12 characters")
print("2. username must not contain spaces")
print("3. username must not contain digits")
user_input = input("")

if(int(len(user_input)) > 12):    
    print(f"${user_input} is greater then 12 character")
elif(user_input.find(" ") != -1):
    print(f"${user_input} has space")
elif(not user_input.isalpha()):
    print(f"${user_input} has digits")
else:
    print(f"${user_input} is VALID")

