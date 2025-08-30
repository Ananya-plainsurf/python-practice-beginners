# python banking program

def show_balance(balance):
    return print(f"Your balance is {balance:.2f} rs")

def deposit():
    amount = float(input("Enter the amount to deposit: "))

    try:
        if amount <= 0:
            print("Invalid!!!!")
            return print("Amount should be greater then 0")
        else:
            return amount
    except:
        print(f"Invalid value {amount}")

def withdraw(balance):
    amount = float(input("Enter the amount to deposit: "))

    if amount <= 0:
        print("Invalid!!!!")
        return print("Amount should be greater then 0")
    elif amount > balance:
        return print("your balance is low, to withdraw!!")
    else:
        return amount

def main():
    balance = 0
    is_running = True

    while is_running:
        print("********************************")
        print("    welcome to net-banking")
        print("********************************")
        print("1. Show balance")
        print("2. deposit balance")
        print("3. withdraw balance")
        print("4. Exit")
        print("********************************")
        choice = input("Enter your choice: ")

        if(choice.isalpha()):
            choice = 0

        choice = int(choice)

        match choice:
            case 1: 
                show_balance(balance)
            case 2:
                try:
                    balance += deposit()
                    print(f"Total balance: {balance}")
                except:
                    print(f"Invalid Amount!!")
            case 3:
                try:
                    balance -= withdraw(balance)
                    print(f"Total balance: {balance}")
                except:
                    print("Invalid Amount!!")
            case 4:
                print("Thank you! have a nice day")
                is_running = False
            case _:
                print("not a valid choice!")

main()