# Create a Python program that simulates a basic ATM withdrawal process using conditional statements.
# 1. Input
# Take two inputs:
# - Account balance (float)
# - Withdrawal amount (float)
# 2. ATM Rules
# Your program must check these conditions:
# 1. Withdrawal amount must be greater than ₹0.
# 2. Withdrawal amount must be a multiple of ₹100.
# 3. Account must have sufficient balance.
# 4. After withdrawal, minimum balance must remain ₹500.

bal = float(input("Enter accout balance"))
withdraw = float(input("Enter Withdrawl Amount"))

if withdraw <=0:
    print("Invaild Withdrawal amount")
elif withdraw % 100 != 0:
    print("Enter withdrawal Amount a multiple of 100")
elif bal < withdraw :
    print("Insufficient balance")
else:
    if bal-withdraw <500:
     print("Not greater then 500")
    else:
     print("Withdraw Sucessful")
     print(f"Remaining Balance : {bal - withdraw}")