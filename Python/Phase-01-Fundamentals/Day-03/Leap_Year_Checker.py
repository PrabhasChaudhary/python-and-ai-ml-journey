# Create a Python program that checks whether a given year is a leap year.
# 1. Input
# Take a year from the user (int).
# 2. Rules
# A year is a leap year if:
# 1. It is divisible by 400.
# 2. OR it is divisible by 4 but NOT divisible by 100.
# Otherwise, it is not a leap year.

year = int(input("Enter the year"))

if year % 4==0 and year %100 !=0:
    print("Leap year")
elif year % 400 ==0:
    print("Leap Year")
else:
    print("not a leap year")