# Write a Python program to display the current date and time.
# Sample Output :
# Current date and time :
# 2014-07-05 14:34:14

import datetime


def main():
    current_date = datetime.datetime.now()
    print("Current date and time: ", current_date)
    print("-------only todays date-----")
    todays_date = datetime.datetime.now().date()
    print("Todays date: ", todays_date)
    print("-------only time-----")
    todays_time = datetime.datetime.now().time()
    print("Todays date: ", todays_time)
    print("-----formatted form------")
    now = datetime.datetime.now()
    formatted = now.strftime("%Y-%m-%d, %H:%M:%S")
    print("Current date and time: ", formatted)


if __name__ == "__main__":
    main()
