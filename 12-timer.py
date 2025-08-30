# Time = sleep function of time module help to execute a function AFTER 
# given amount of time

# take input from user for how much time user wants py to sleep 
import time
user_time = int(input("Enter the time in seconds: "))

# for x in range(1,user_time+1):
#     print(x)
#     time.sleep(1)

# print("TIMES UP!")

# # in reverse
# for x in range(user_time,0,-1):
#     print(x)
#     time.sleep(1)

# print("TIMES UP!")


print("---------------Timer----------------")

for x in range(user_time,0,-1):
    seconds = int(x % 60)
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
print("TIMES UP!")
