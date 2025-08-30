name = input("Enter any string: ")

result = len(name)
result = name.find("a")
# Enter any string: ananya
# 0
# Enter any string: Ananya
# 2
result = name.rfind("n")
# Enter any string: ananya
# 3
result = name.capitalize()
# Enter any string: ananya mondal 
# Ananya mondal
# Enter any string: my name is ananya 
# My name is ananya 
result = name.upper()
# Enter any string: ananya mondal 
# ANANYA MONDAL 
result = name.lower()
# Enter any string: ANANYA MONDAL
# ananya mondal
result = name.isdigit()
# Enter any string: ananya
# False
# Enter any string: anu12
# False
# Enter any string: 123
# True
result = name.isalpha()
# Enter any string: anaya
# True
# Enter any string: ananya12
# False
result = name.count("a")
# Enter any string: ananya mondal 
# 4
result = name.replace("a","-")
print(result)