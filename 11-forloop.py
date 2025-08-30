# for loops = execute a block of code a fixed number of times.
                # you can iterate over a range, string, sequence, etc

# for x in range(1,11):    # this will count from 1 - 10 
#     print(x) 


# print happy new year count down
for x in reversed(range(1,11)):
    print(x)
print("Happy new Year")
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# Happy new Year
print("========================================")

creditCard = "213121-143234-1232"
sum = ""
for x in creditCard:
    sum += x
print(f"Output is {sum}") 
# Output is 213121-143234-1232
print("========================================")


creditCard = "213121-143234-1230"
sum = ""
for x in creditCard[::-1]:
    sum += x
print(f"Output is {sum}") 
# in reverse order: Output is 0321-432341-121312
print("========================================")


# continue: to skip over the iteration we can you the continue keyword
for x in range(1,21):
    if x == 13:
        continue
    else:
        print(x)
print("========================================")

# break - will break out of the for loop
for x in range(1,11):
    if x == 8:
        break
    else:
        print(x)

 