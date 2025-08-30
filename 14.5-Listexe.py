#  1. Sum of All Elements
# Problem: Write a program to accept a list of numbers from the user and print the sum of all 
# elements.

# num_list =[]

# while True:
#     num = input("Enter numbers to get sum of all (q to Quit): ")
#     if num.lower() == "q":
#         break
#     else:
#         num_list.append(float(num))

# sum = 0
# for num in num_list:
#     sum += num

# print(f"Sum of all numbers {num_list} is: {sum:.2f}")


# print("-------------------------------------------------")

#  2. Remove Duplicates
# Problem: Given a list with duplicate elements, 
# remove all duplicates and return the new list.

# duplicate_list = [1,2,3,4,53,1,3,11,1,3]

# new_list = []
# for dup in duplicate_list:
#     if(new_list.count(dup) == 0):
#         new_list.append(dup)

# print(new_list)

# print("-------------------------------------------------")

#  3. Find Second Largest Number
# Problem: Find the second largest number in a list without using 
# the sort() function.

num_list = [34,23,1,43,52,23,54,7,68,9]

max_num = 0
second_max_num = 0

for num in num_list:
    if num > max_num:
        second_max_num = max_num
        max_num = num
    elif max_num > num > second_max_num:
        second_max_num = num

print(f"Maximum number in this {num_list} is: {max_num}")
print(f"Second Maximum number in this {num_list} is: {second_max_num}")

print(float('-inf'))