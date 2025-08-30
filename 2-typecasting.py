# Typecasting => 
#   it is a process of converting a variable from one data type to another
#   string -> number | number -> float | number -> string
#   int() | str() | bool() | float()
#   we can know the type of a variable using type() fn
# Specially used as the time of user input because they are mostly of string type

name = "ananya"
age = 27
gpa = 6.7
is_student = False

print(f"What is the type of name var before typecasting: {type(name)} - {name}")
name = bool(name)
print(f"What is the type of name var after typecasting: {type(name)} - {name}")
no_name  = ""
print(f"What is the type of no_name var before typecasting: {type(no_name)} - {no_name}")
no_name = bool(no_name)
print(f"What is the type of no_name var after typecasting: {type(no_name)} - {no_name}")

# ----------------------------------------------
print(f"What is the type of age var before typecasting: {type(age)} - {age}")
age = float(age)
print(f"What is the type of age var after typecasting: {type(age)} - {age}")

print(f"What is the type of age var before typecasting: {type(age)} - {age}")
age = str(age)
print(f"What is the type of age var after typecasting: {type(age)} - {age}")


# ----------------------------------------------
print(f"What is the type of gpa var before typecasting: {type(gpa)} - {gpa}")
gpa = int(gpa)
print(f"What is the type of gpa var after typecasting: {type(gpa)} - {gpa}")


