# make a phone number pad 
# 1 2 3
# 4 5 6 
# 7 8 9 
# * 0 #
# TIP: we will use tuple because it is fast 
# ordered and cannot be changeable

num_pad = ((1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#"))

for row in num_pad:
    for column in row:
        print(column,end=" ")
    print()