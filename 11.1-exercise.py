# # Print the first 10 natural numbers using for loop.

# for x in range(1,11):
#     print(x)

# # Example 2: Python program to print all the even numbers within the given range.
# n = input("Enter a range to see all even number in them: ")

# while not n.isdigit():
#     print("Range entered is not valid!")
#     n = input("Please enter valid Range: ")

# n = int(n)
# for i in range(1,n + 1):
#     if i%2 == 0:
#         print(i)

# Example 3: Python program to calculate the sum of all numbers from 1 to a given number.
# n = input("Enter a range to get sum: ")

# while not n.isdigit():
#     print(f"{n} is not a valid number")
#     n = input("Please enter a range to get sum: ")

# n = int(n)

# sum = 0

# for x in range(1,n+1):
#     sum += x

# print(f"Sum is: {sum}")

# Python program to calculate the sum of all the odd numbers within the given range.

# n = input("Please enter a range to get sum of odd numbers: ")

# while not n.isdigit():
#     print(f"{n} is not a valid number!")
#     n = input("Please re-enter a valid number: ")

# n = int(n)

# total = 0 

# for x in range(1, n+1):
#     if x %2 != 0:
#         total += x

# print(f"Total of all odd number with in the range of {n}: {total}")

# Example 5: Python program to print a multiplication table of a given number

# n = input("Enter a number to get multiplication table: ")

# while not n.isdigit():
#     print(f"{n} is not a valid number!")
#     n = input("Re-Enter a valid number: ")

# n = int(n)
# for x in range(1,11):
#     print(f"{n} x {x} = {n*x}")

# Example 6: Python program to display numbers from a list using a for loop.
# n = [1,2,3,4,5]

# for x in n:
#     print(x)
# print("2 different ways above: without index below: with index")
# for x in range(0,len(n)):
#     print(n[x])

# # write a program to accept array from user 

# user_input = input("Enter numbers separated by spaces: ")
# num = user_input.split(",")

# for x in num:
#     print(int(x))

# Example 7: Python program to count the total number of digits in a number.

# n = input("Enter digits: ")
# total = 0

# for x in n:
#     total += 1

# print(f"total number of digits are: {total}")

# Example 8: Python program to check if the given string is a palindrome.

# userInput = input("Enter to check if Palindrome: ")

# left = 0
# right = len(userInput) - 1

# flag = True
# while left < right:
#     if userInput[left] != userInput[right]:
#         flag = False
#         break
#     left += 1
#     right -= 1

# print(flag)
# answer = userInput + " is a palindrome" if flag == True else userInput + " is not a palindrome"


# print(answer)

# print("ABOVE: one way of doing ||| BELOW: another way of doing")

# Example 9: Python program that accepts a word from the user and reverses it.
# userInput2 = input("Enter to check if Palindrome: ")

# if userInput2 == userInput2[::-1]:
#     print(f"{userInput2} is a palindrome")
# else:
#     print(f"{userInput2} is not a palindrome")

# Python program to check if a given number is an Armstrong number

arm_strong_num = input("Enter number to check the Armstrong value: ")

length = len(arm_strong_num)

total = 0

for x in arm_strong_num:
   print(x," total ",length)
   total += pow(int(x),length)

print("is Armstrong" if str(total) == arm_strong_num else "Not Armstrong" )