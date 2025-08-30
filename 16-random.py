import random

print("Using int direct in the randint")
number = random.randint(1,10)
print(number)
print("------------------------")

print("Using int variables in the randint")
low = 1
high = 50
print(random.randint(low,high))

print("------------------------")

print("Making choices")
options = ("rock","paper","scissors")

print(random.choice(options))

print("------------------------")

print("Shuffling example with card shuffling")

cards = ["A","2","3","4","5","6","7","8","9","10","K","Q","J"]
random.shuffle(cards)
print(cards)