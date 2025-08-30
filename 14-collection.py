# collection = single "variable" used to store multiple values

# list    = [] ordered and changeable. Duplicate
# set     = {} unordered and immutable, but Add/Remove. no duplicate
# tuple   = () ordered and unchangeable. Duplicates, Faster




# list
# fruits = ['apple','banana','mango','coconut']

# fruits.append("pineapple")
# fruits.remove("banana")
# fruits.insert(2,"MAN")
# fruits.reverse()

# print(fruits)

# set 
# fruits = {'apple','banana','coconut','orange'} 
# # set is unordered
# # every time code executes the order changes
# print(len(fruits))
# print(fruits.add("Ananya"))
# print(fruits.remove("apple"))
# print("banana" in fruits)

# print(fruits)

# Tuples
fruits = ("apple","banana","cherry")

print(fruits.count("apple"))

for x in fruits:
    print(x)