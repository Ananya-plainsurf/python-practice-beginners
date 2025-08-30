# shopping cart program using List 

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input("Enter the price: $"))
        foods.append(food)
        prices.append(price)

print("=== YOUR CART ===")
for x in foods:
    print(x,end=" ")

print("")
for y in prices:
    total += y

print(f"Your total is: ${total}")