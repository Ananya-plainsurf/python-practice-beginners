# if-else - if else statement is used to do the conditional check 

# write a calculator program performing operation (+, * , - , /)

operator = input("Enter any operator of your choice (+,-,*,/): ")
int1 = float(input("Enter 1st number: "))
int2 = float(input("Enter 2st number: "))

if operator == "+":
    print(f"{round(int1+int2,2)}")
elif operator == "-":
    print(f"{round(int1-int2,2)}")
elif operator == "*":
    print(f"{round(int1*int2,2)}")
elif operator == "/":
    print(f"{round(int1/int2,2)}")
else:
    print(f"This {operator} operator is not valid")