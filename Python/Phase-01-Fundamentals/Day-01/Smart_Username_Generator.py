# Smart Username Generator
# Ask the user for:
# 1. First name
# 2. Last name
# 3. Birth year
# 4. City
# Generate three different usernames using string concatenation and slicing.

# Example combinations:
# - First name + birth year
# - First four characters of first name + last name
# - First two characters of city + first name + birth year

print("================================")
print("        USERNAME GENERATOR")
print("================================")


first = input("First name:").strip().title()
last = input("Last name:").strip().title()
year = int(input("Birth Year:"))
city = input("City").strip().title()


print("================================")
print("        GENERATED USERNAME")
print("================================")

user1 = first+str(year)
user2 = first[0:4]+last
user3 =city[:2]+first+str(year)

print(f"Username 1: {user1}")
print(f"Username 2: {user2}")
print(f"Username 3: {user3}")

