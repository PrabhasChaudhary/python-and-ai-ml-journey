# Q1. Basic Calculator
# Create a program that takes two numbers from the user.

# Calculate and display:
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Floor Division
# 6. Remainder

# first = int(input("Enter First Number:"))
# sec = int(input("Enter second Number:"))
# print(f"Addition: {first+sec}")
# print(f"Subtraction: {first-sec}")
# print(f"Multiplication: {first*sec}")
# print(f"Division: {first/sec:.4f}")
# print(f"Floor Division: {first//sec}")
# print(f"Remainder: {first%sec}")

# Q2. Even or Odd Calculator
# Take an integer from the user.

# Use the modulus operator % to calculate the remainder when divided by 2.

# Display:
# - Number
# - Remainder

# num = int(input("Enter a number:"))
# print(f"Number: {num}")
# print(f"Remainder: {num%2}")

# Q3. Seconds Converter
# Create a program that converts total seconds into minutes and remaining seconds.

# Use:
# - Floor division //
# - Modulus %

# sec = int(input("Enter total seconds: "))

# print(f"Minutes: {sec//60}")
# print(f"Remaining Seconds: {sec%60}")

# Q4. Simple Interest Calculator
# Create a Python program that calculates simple interest.

# Take input:
# 1. Principal amount
# 2. Annual interest rate
# 3. Time in years
# Calculate:
# - Simple Interest
# - Total Amount = Principal + Simple Interest

# p = int(input("Principal amount:"))
# r = int(input("Annual Interest Rate:"))
# t = int(input("TIME (in years):"))

# s = (p*r*t)/100

# print(f"Simple Interest: ₹{s:.0f}")
# print(f"Total Amount: ₹{p+s:.0f}")

# Q5 – Days Converter
# Create a Python program that converts the total number of days into:
# 1. Complete years
# 2. Remaining days
# Assumption: 1 year = 365 days.
# Formula
# - Complete Years = Total Days // 365
# - Remaining Days = Total Days % 365

# days = int(input("Enter Total Days: "))

# print("================================")
# print("        DAYS CONVERTER")
# print("================================")

# print(f"Total Days: {days}")
# print(f"Complete Years: {days//365}")
# print(f"Remaining Days: {days%365}")

# Q6.
# Create a Python program that calculates a customer's electricity bill.
# Step 1: Take User Input
# Ask the user for:
# 1. Customer name
# 2. Units consumed
# 3. Price per unit
# Step 2: Calculate
# Use these formulas:
#Electricity Charge: Units Consumed × Price Per Unit
# Fixed Charge: ₹100
# Final Bill:Electricity Charge + Fixed Charge

name = input("Customer Name: ").strip().title()
unit = int(input("Units Consumed: "))
price = float(input("Price Per Unit: "))

print("========================================")
print("          ELECTRICITY BILL")
print("========================================")

print(f"Customer Name: {name}")
print(f"Units Consumed: {unit}")
print(f"Price Per Unit: ₹{price}")

print("----------------------------------------")
elec = unit * price
fixed = 100.00
final = elec +fixed

print(f" Electricity Charge:  ₹{elec:.2f}")
print(f" Fixed Charge:        ₹{fixed} ")
print("----------------------------------------")

print(f"TOTAL BILL:             ₹{final}")
 