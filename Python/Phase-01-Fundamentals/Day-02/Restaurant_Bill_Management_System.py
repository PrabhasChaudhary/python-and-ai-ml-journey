# Create a Python program that calculates a restaurant bill, including discount, GST, tip and splitting the bill among friends.
# Requirements
# Take the following inputs:
# 1. Customer name (str)
# 2. Restaurant name (str)
# 3. Original bill amount (float)
# 4. Discount percentage (float)
# 5. GST percentage (float)
# 6. Tip percentage (float)
# 7. Number of people splitting the bill (int)

# Calculations
# Step 1: Discount Amount
# Discount = OriginalBill \times \frac{Discount\%}{100}
# Step 2: Bill After Discount
# DiscountedBill = OriginalBill - Discount
# Step 3: GST Amount
# GST = DiscountedBill \times \frac{GST\%}{100}
# Step 4: Bill After GST
# BillAfterGST = DiscountedBill + GST
# Step 5: Tip Amount
# Calculate the tip on the bill after GST.
# Tip = BillAfterGST \times \frac{Tip\%}{100}
# Step 6: Final Bill
# FinalBill = BillAfterGST + Tip
# Step 7: Per Person Payment
# PerPerson = \frac{FinalBill}{NumberOfPeople}

cus = input("Customer Name:").strip().title()
res = input("Restaurant Name:").strip().title()
org = float(input("Original Bill:"))
dis = float(input("Discount"))
gst = float(input("GST"))
tip = float(input("Tip:"))
n = int(input("Number of People"))

dis_amt = org * dis/100
dis_bill = org - dis_amt
gst_bill = dis_bill * gst/100
bfg = dis_bill +gst_bill
tip_amt = bfg * tip/100
final = bfg + tip_amt
per = final/n

print("""========================================
        RESTAURANT BILL RECEIPT
========================================""")

print(f"Customer: {cus}")
print(f"Restaurant: {res}")

print(f"Original Bill:            ₹{org:.2f}")
print(f"Discount({dis}%)          ₹{dis_amt:.2f}")    
print(f"Discounted Bill:          ₹{dis_bill:.2f}")
print(f"GST ({gst}%)              ₹{gst_bill:.2f}")
print(f"Bill After GST:           ₹{bfg:.2f}")
print(f"Tip ({tip}%):             ₹{tip_amt:.2f}") 

print("----------------------------------------")
print(f"Final Bill:               ₹{final:.2f}")
print(f"People:                    {n}")
print(f"Per Person:               ₹{per:.2f}")