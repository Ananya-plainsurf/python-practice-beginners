# problem => like in every movie theater we have a counter to buy stuffs
# we need to create a program so that we can show what is in the cart
# and what is the total 


menu = {"pizza": 3.00,
        "nachos": 4.50,
        "popcorn": 6.00,
        "fries": 2.50,
        "chips": 1.00,
        "pretzel": 3.50,
        "soda": 3.00,
        "lemonade": 4.25}

cart = []
total = 0

print("----------------")
print("     MENU       ")
print("----------------")

for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")

print("----------------")

while True:
    food = input("Select an item (q to Quit): ")

    if food.lower() == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
    else:
        print(f"{food} is not in the Menu! Check the menu again you blind D@")

print("Your cart items are")
for food in cart:
    total += menu.get(food)
    print(food, end=" | ")

print(f"total is: ${total}")