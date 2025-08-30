# modules = a file containing code you want to include
#           in your program use 'import' to include a module
#           (built-in or your own) useful to break up a
#           large program reusable separate files

import moduleexamp
result = moduleexamp.square(4)
print("square ",result)

result = moduleexamp.area_of_rec(7,5)
print(f"rectangle {result}")

result = moduleexamp.circumference(6)
print(f"circumference {result}")


