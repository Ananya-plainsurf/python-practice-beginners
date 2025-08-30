# python weight converter 

weight = float(input("Enter your weight: "))
unit = input("Kilogram or pounds? (k or l): ")

if unit =="k":
    weight = weight * 2.205
    unit = "Lbs."
    print(f"your weight is: {weight} {unit}")
elif unit == "l":
    weight = weight / 2.205
    unit = "Kgs."
    print(f"your weight is: {weight} {unit}")
else:
    print(f"{unit} was not valid")
