# Unpack Tuple
# Problem: Given a tuple of three elements, unpack them into three 
# variables and print each.

# my_tuple = ("apple", "banana", "mango")

# fruit1, fruit2, fruit3 = my_tuple

# print(fruit1)
# print(fruit2)
# print(fruit3)

# print("---------------------------------")

# Swap Tuples
# Problem: Given two tuples, swap their contents without using a temporary variable.


# tuple1 = (1,2,3)
# tuple2 = (4,5,6)

# tuple1,tuple2 = tuple2 , tuple1

# print(tuple1)
# print(tuple2)

# print("---------------------------------")

# Tuple to Dictionary
# Problem: Convert a list of tuples (key, value) into a dictionary.
# Example: [('a', 1), ('b', 2)] → {'a': 1, 'b': 2}

tuple_list = [('a',1),('b',2),('c',3)]

result = dict(tuple_list)

print(result)