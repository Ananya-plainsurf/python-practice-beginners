# dictionary = a collection of { key: value } pairs
#              ordered and changeable. NO duplicates

# dictionary is like an object in JS 
# just like object have 
# Object_name.keys(<some operation>)
# Object_name.values(<some operation>)
# Object_name.entries(<some operation>)
# similarly dictionary works 

capitals = {"USA": "Washing D.C",
            "India": "Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

print(capitals.get("India"))
print("----------------------")
for x in capitals.keys():
    print(x)
print("----------------------")

for y in capitals.values():
    print(y)
print("----------------------")

for key,value in capitals.items():
    print(f"{key}: {value}")