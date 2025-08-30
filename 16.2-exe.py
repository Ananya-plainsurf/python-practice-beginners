import random

options =("rock","paper","scissors")

player = None
computer = random.choice(options)


while player not in options:
    player = input(f"Enter a choice {options}: ")

print(player)
print(computer)

if player == computer:
    print("It's a tie!")
elif player == "rock" and computer == "scissors":
    print("You Win!")
elif player == "paper" and computer == "rock":
    print("You Win!")
elif player == "scissors" and computer == "paper":
    print("You Win!")
elif computer == "rock" and player == "scissors":
    print("Computer Win!")
elif computer == "paper" and player == "rock":
    print("Computer Win!")
elif computer == "scissors" and player == "paper":
    print("Computer Win!")