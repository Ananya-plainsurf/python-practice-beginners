# functions => A block of reusable code
#               place () after the function name to invoke it

# def handle_happy_birthday(name):
#     print("Hey its my happy birthday!")
#     print("You are old!")
#     print(f"I am {name}")

# handle_happy_birthday("Ananya")
# handle_happy_birthday("Bhaskar")

# write a program to do calculations

def handleAddition(x, y):
    print(f"Addition of {x} + {y} = {x + y}") 

def handleSubtraction(x, y):
    print(f"Subtraction of {x} - {y} = {x - y}") 

def handleMultiplication(x, y):
    print(f"Multiplication of {x} * {y} = {x * y}") 

def handleDivision(x, y):
    if y == 0:
        print("Error: Division by zero!")
    else:
        print(f"Division of {x} / {y} = {x / y}") 

def handleModOf(x, y):
    if y == 0:
        print("Error: Modulo by zero!")
    else:
        print(f"Mod of {x} % {y} = {x % y}") 

is_running = True

while is_running:
    print("\nPlease enter your input for calculation")
    operation = input("Operation to perform (+, -, *, /, %, q to quit): ").strip()

    if operation == 'q':
        print("Thanks for using the calculator. Goodbye!")
        break

    if operation not in ['+', '-', '*', '/', '%']:
        print("Invalid operation. Please try again.")
        continue

    try:
        x = float(input("x: "))
        y = float(input("y: "))
    except ValueError:
        print("Invalid number entered. Please try again.")
        continue

    if operation == "+":
        handleAddition(x, y)
    elif operation == '-':
        handleSubtraction(x, y)
    elif operation == "*":
        handleMultiplication(x, y)
    elif operation == "/":
        handleDivision(x, y)
    elif operation == "%":
        handleModOf(x, y)

