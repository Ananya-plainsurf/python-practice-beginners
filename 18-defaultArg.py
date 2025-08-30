# arguments = an arguments preceded by an identifier
#             helps with readability
#             order of arguments doesn't matter
#             1. positional 2. default 3. keyword 4. arbitrary   
# write a count up timer program 

# default arguments 
import time 

def count_up(end,start = 0):
    for x in range(start,end + 1):
        print(x)
        time.sleep(1)
    print("DONE!!")

# count_up(10)

# position arguments 

def position_args(greet, title,first,last):
    print(f"{greet}! {title}.{first} {last}")

position_args("Hello", "Mrs", "Ananya", "Koley")

# keyword arguments ->positional argument should be placed 1st before
# keyword arguments 

def position_args(greet, title,first,last):
    print(f"{greet}! {title}.{first} {last}")

position_args("Hello", first="Ananya", last="Koley",title="Mrs")

# arbitrary arguments => they are type of arguments where number of
#                        incoming params are not known
# *args => allows you to pass multiple non-key arguments
# **kwargs => allows you to pass multiple keywords-arguments
#              * unpacking operator


# args example
def add(*nums):
    total = 0
    for num in nums:
        total += num
    return print(total)

add(4) #O/p -> 4
add(1,2,3,4,5,6) #O/p -> 21

# args example
def display_name(*args):
    for arg in args:
        print(arg, end=" ")


display_name("Mr.", "Bhaskar","koley","is","angry")

# kwargs example 
def address(**kw_address):
    for key,values in kw_address.items():
        print(f"{key}: {values}")

address(street="123, colony",
        area="Savedi",
        dis="A'nagar",
        pin="414003")