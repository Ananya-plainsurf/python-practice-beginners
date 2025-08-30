# conditional expression => A one-line shortcut for the if-else statement,
#    - also known as ternary operator in other programming languages 
#    - x if condition else y

# determine EVEN or ODD
nums = 6
print("EVEN" if (nums%2 ==0) else "ODD")

# determine a greater then b
a = 10 
b = 2
print("a greater then b" if(a>b) else "b greater then a")
print(a)
# determine if minor or adult 
a = 24
print("Person is Adult" if(a>24) else "Person is minor", a)