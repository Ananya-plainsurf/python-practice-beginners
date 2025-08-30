# python slot game 
# just like the spinner in the casino 
import random

def spinner():
    spinner_list = ['🍒' ,'🍉' ,'🍋' ,'🔔', '🌟']
    return [random.choice(spinner_list) for _ in range(3)]

def print_spin(rows):
    print("******************")
    print(" | ".join(rows))
    print("******************")

def payout(rows):
    if rows[0] == rows[1] == rows[2]:
        if rows[0] == "🍒":
            return 3
        elif rows[0] == '🍉':
            return 4
        elif rows[0] == "🍋":
            return 5
        elif rows[0] == "🔔":
            return 9
        else:
            return 10
    else:
        return 0

def main():
    print("*************************")
    print("Welcome to the slots game")
    print("symbols: 🍒 🍉 🍋 🔔 🌟")
    print("*************************")
    is_running = True
    balance = input("Enter the starting balance: ")
        
    if not balance.isdigit():
        print("Please enter valid amount!")
    else:
        print(f"Your balance is: {balance}")
        balance = float(balance)

    while is_running:
        
        bet = input("Enter amount for the bet: ")

        if not bet.isdigit():
            print("Please enter valid bet!!")
            continue
        elif float(bet) <= 0:
            print("Please enter bet amount greater then 0")
            continue
        else:
            bet = float(bet)
        
        rows = spinner()
        print_spin(rows)
        balance -= bet
        payout_balance = payout(rows)
        balance += payout_balance
        print(f"your payout balance is: {payout_balance}")
        # exit section
        game_continue = input("Exit (Y/N): ").lower()

        if game_continue == "y":
            continue
        else:
            print(f"Your total balance is: {balance}")
            is_running= False
            
if __name__ == "__main__":
    main()
