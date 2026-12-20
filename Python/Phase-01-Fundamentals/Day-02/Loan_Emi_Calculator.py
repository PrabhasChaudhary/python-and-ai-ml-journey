# Problem Statement
# Create a Python program that calculates the monthly EMI of a loan.
# Step 1: Take User Input
# Ask the user for:
# 1. Loan amount (Principal)
# 2. Annual interest rate (%)
# 3. Loan duration (years)
# Step 2: Calculate
# First calculate monthly interest rate:
# r = frac{\text{Annual Interest Rate}}{12 \times 100}
# Calculate total number of monthly payments:
# n = text{Years} \times 12
# Then calculate EMI:
# EMI = frac{P \times r \times (1+r)^n}{(1+r)^n-1}
# Where:
# - P = Principal loan amount
# - r = Monthly interest rate
# - n = Total monthly payments

loan = float(input("Loan Amount: "))
rate = float(input("Annual Interest Rate: "))
d = float(input("Loan Duration: "))

print("""================================
         LOAN EMI CALCULATOR
================================
""")
print(f"Loan Amount: ₹{loan}")
print(f"Interest Rate: {rate:.0f}%")
print(f"Duration: {d:.0f} Years")

r = rate/(12*100)
n = d *12
emi = (loan*r*((1+r)**n))/(((1+r)**n)-1)

print(f"Monthly EMI: ₹{emi:.2f}")
print(f"Total Payment: ₹{emi*n:.2f}")
print(f"Total Interest: ₹{(emi*n)-loan:.2f}")


