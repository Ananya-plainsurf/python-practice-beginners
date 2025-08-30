# nested loop => A loop within another loop (outer, inner)
                # outer loop:
                #         inner loop:

# print 1 - 9 (3 times) one after the another

for y in range(3):
    for x in range(0,9):
        print(x,end=" ") # the value in end = "" can be any thing <space> / - / ? anything
    print("")
# o/p:
# 0 1 2 3 4 5 6 7 8 
# 0 1 2 3 4 5 6 7 8 
# 0 1 2 3 4 5 6 7 8

userInput = int(input("Enter no of rows to see triangle: "))

for x in range(userInput):
    for y in range(0,x+1):
        print("*",end=" ")
    print("")

# o/p:
# Enter no of rows to see triangle: 6
# * 
# * *
# * * *
# * * * *
# * * * * *
# * * * * * *

for x in range(1,userInput+1):
    for y in range(userInput - x):
        print(" ", end=" ")
    for k in range(x):
        print("*", end=" ")
    print("")
#     *
#   * *
# * * *

for x in range(1, userInput + 1):
    for y in range(userInput - x):
        print(" ",end=" ")
    for k in range(x + x):
        print("*", end=" ")
    print("")

#     * *
#   * * * *
# * * * * * *
print("--------------------")
for x in range(0,userInput+1):
    for k in range(x):
        print(" ", end=" ")
    for y in range((userInput - x)+(userInput - x)):
        print("*",end=" ")
    print("")

# * * * * * *
#   * * * *
#     * *

for x in range(1, userInput + 1):
    for y in range(userInput - x):
        print(" ",end=" ")
    for k in range(x + x):
        print("*", end=" ")
    print("")
for x in range(0,userInput+1):
    for k in range(x):
        print(" ", end=" ")
    for y in range((userInput - x)+(userInput - x)):
        print("*",end=" ")
    print("")


#           * *
#         * * * *
#       * * * * * *
#     * * * * * * * *
#   * * * * * * * * * *
# * * * * * * * * * * * *
# * * * * * * * * * * * *
#   * * * * * * * * * *
#     * * * * * * * *
#       * * * * * *
#         * * * *
#           * *

for x in range(1, userInput + 1):
    for y in range(userInput - x):
        print(" ",end=" ")
    for k in range(x + x):
        print("*", end=" ")
    print("")
# for x in range(0,userInput+1):
    for k in range(x):
        print(" ", end=" ")
    for y in range((userInput - x)+(userInput - x)):
        print("*",end=" ")
    print("")

#           * *
#   * * * * * * * * * *
#         * * * *
#     * * * * * * * *
#       * * * * * *
#       * * * * * *
#     * * * * * * * *
#         * * * *
#   * * * * * * * * * *
#           * *
# * * * * * * * * * * * *


