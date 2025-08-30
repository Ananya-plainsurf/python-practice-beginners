# list comprehension = A concise way to create lists in python
#       compact and easier to read that traditional loops
#       [expression for value in iterable if condition]


# tradition method
double = []

for x in range(1,11):
    double.append(x*2)

print(double)


# list comprehension 

double = [x*2 for x in range(1,11)]

print("List comprehension ",double)

double2 = [x*2 for x in range(1,11) if x%2 == 0]
print("list comprehension with condition ",double2)