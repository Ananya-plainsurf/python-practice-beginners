# Exception = An event that interrupts the flow of a program
# (ZeroDivisionError, TypeError, ValueError)
# 1. try 2. except 3. finally
#

try:
    num = int(input("Enter a number: "))
    print(1 / num)
except ZeroDivisionError:
    print(
        "You are having an error, you can't divide by 0",
    )
except ValueError:
    print("Enter only number!!!")
finally:
    print("I will be called anyways")
