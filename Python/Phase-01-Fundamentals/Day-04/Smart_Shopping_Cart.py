# Smart Shopping Cart

# Requirements:
# 1. Add 2 new products.
# 2. Insert a product at index 2.
# 3. Remove a product entered by the user.
# 4. Remove the last product using pop().
# 5. Display the first and last products.
# 6. Display the total number of products.
# 7. Display the final cart in reverse order.

# Concepts: append(), insert(), remove(), pop(), indexing, slicing, len().

cart = ["Milk", "Bread", "Eggs", "Butter", "Rice"]

# cart.append("Fish")
# cart.append("Coffee")

cart.extend(["Fish","Coffee"])
cart.insert(2,"Roti")
product = input("Enter product to remove: ").strip().title()

if product in cart:
    cart.remove(product)
else:
    print("Product not found!")

cart.pop()
print(cart[0])
print(cart[len(cart)-1])

print(len(cart))
print(cart[::-1])