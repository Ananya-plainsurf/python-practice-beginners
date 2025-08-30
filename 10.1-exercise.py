# calculate the compound interest 
# formula => total = p (1 + r/n)^t n=100

principle = 0
time = 0
rate = 0

while(principle <= 0):
    principle = float(input("Principle amount should be more then 0: "))

while(rate <= 0):
    rate = float(input("Rate of interest amount should be more then 0: "))

while(time <= 0):
    time = float(input("Time amount should be more then 0: "))

total = principle * pow((1 + rate/100),time)

print(f"Balance after {time}/year, with the principle of {principle} at the rate of {rate} is: {total:.2f} rs")