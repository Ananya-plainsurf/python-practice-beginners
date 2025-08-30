# Exercise 2 - Shopping cart program

item = input("What item are you buying: ")
price = float(input("What is the price: "))
quantity = int(input("How many are you buying: "))

total = price * quantity
print(f"you have bought {quantity} - {item} at a price of {price} and your total is {total} ")