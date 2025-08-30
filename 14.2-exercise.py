# 2d lists print list item just like a metrics

fruits = ['apple','banana','orange']
cars = ['nexon','altros','punch']
place = ['nagpur', 'goa', 'WB']

things = [fruits,cars,place]

for x in range(0,len(things)):
    element = things[x]
    for y in range(0, len(element)):
        print(element[y], end=" | ")
    print("")
    