# Smart Product Invoice
# Create a product invoice calculator.

# Ask the user for:
# 1. Product name
# 2. Product price
# 3. Quantity
# 4. Discount percentage
# 5. GST percentage
# Calculate:
# - Subtotal = Price × Quantity
# - Discount Amount = Subtotal × Discount / 100
# - Taxable Amount = Subtotal − Discount Amount
# - GST Amount = Taxable Amount × GST / 100
# - Final Amount = Taxable Amount + GST Amount

name = input("Product name: ").strip().title()
price = float(input("Product Price: "))
qnt = int(input("Quantity: "))
dis = float(input("Discount: "))
gst = float(input("GST: "))

sub = price*qnt 
dis_amt = sub*dis/100
tax_amt = sub - dis_amt
gst_amt = tax_amt *gst/100
final = tax_amt + gst_amt

print("========================================")
print("           PRODUCT INVOICE")
print("========================================")

print(f"Product Name: {name}")
print(f"price: ₹{price:.2f}")
print(f"Quantity: {qnt}")

print("----------------------------------------")
print(f"Subtotal:                 ₹{sub:.2f}")
print(f"Discount ({dis}%):         ₹{dis_amt:.2f}")
print("----------------------------------------")
print(f"Taxable Amount:            ₹{tax_amt:.2f}")
print(f"GST ({gst}%):              ₹{gst_amt:.2f}")
print("----------------------------------------")
print(f"Final amount:              ₹{final:.2f}")
print("========================================")
print("      THANK YOU FOR SHOPPING!")
print("========================================")