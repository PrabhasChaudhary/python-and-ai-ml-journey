# Build a Python program that calculates an electricity bill based on the number of units consumed.
# 1. Input
# Take these inputs:
# - Customer name (str)
# - Electricity units consumed (int)
# 2. Electricity Rate Slabs

# Electricity consumption	Rate

# First 100 units	₹5/unit
# Next 100 units (101–200)	₹7/unit
# Above 200 units	₹10/unit

cus = input("Enter Customer Name:")
unit = int(input("Units Consumed"))

if unit <100:
    print(unit*5)
elif unit <200 :
    print((100*5)+((unit-100)*7))
else:
    print((100*5)+(100*7)+((unit-200)*10))