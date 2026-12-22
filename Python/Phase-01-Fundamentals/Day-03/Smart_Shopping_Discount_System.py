# Build a shopping discount calculator that gives discounts based on purchase amount and membership status.
# 1. Input
# Take these inputs:
# 1. Customer name (str)
# 2. Purchase amount (float)
# 3. Membership status (str) — yes or no

# 2. Discount Rules
# Base discount according to purchase amount:
# Purchase amount	Discount
# Below ₹1,000	0%
# ₹1,000 – ₹4,999.99	5%
# ₹5,000 – ₹9,999.99	10%
# ₹10,000 or above	15%
# Additional membership discount:

# Premium members receive an extra 5 percentage points discount.

# For example:
# - Purchase = ₹6,000
# - Base discount = 10%
# - Premium membership = Yes
# - Total discount = 15%
# 3. Calculations
# DiscountAmount = PurchaseAmount \times \frac{TotalDiscount}{100}
# FinalPayment = PurchaseAmount - DiscountAmount


name = input("Customer Name:").strip().title()
amt = float(input("Purchase Amount:"))
prem = input("Premium Member?").strip().lower()

print("""================================
       SHOPPING RECEIPT
================================""")

print(f"Customer: {name}")
print(f"Purchase Amount: ₹{amt:.2f}")

if amt <0 and amt<1000:
    dis = 0
elif amt<5000:
    dis = 5
elif amt<10000:
    dis = 10
else:
    dis = 15

print(f"Base Discount= {dis}%") 

if prem == "yes":
    dis += 5
    print(f"Premium Membership= 5%")
elif prem == "no":
    dis +=0
    print(f"Premium Membership= 0%")
else:
    print("invalid input")


print(f"Total Discount= {dis}%")

disamt = amt * dis/100
final = amt - disamt

print(f"Discount Amount: ₹{disamt:.2f}")
print(f"Final Payment: ₹{final:.2f}")