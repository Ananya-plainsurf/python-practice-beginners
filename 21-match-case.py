# Match-case statement (switch): An alternative to using many 'elif'
#           statements execute some code if a value matches
#           a 'case' 
#           Benefits: cleaner and syntax in more readable  

def day_of_week(day):
    match day:
        case 1:
            return "Sunday"
        case 2:
            return "Monday"
        case 3:
            return "Tuesday"
        case 4:
            return "Wednesday"
        case 5:
            return "Thursday"
        case 6:
            return "Friday"
        case 7:
            return "Saturday"
        case _:
            return "no matching day"
        
print(day_of_week(5))


def is_weekend(day):
    match day:
        case "Saturday" |"Sunday":
            return print("yes it is a Weekend!!!")
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return print("Fuckkkkk!! go to work")
        case _:
            return print("check the input dum ass!")
        
is_weekend("___")
is_weekend("Monday")
is_weekend("Sunday")