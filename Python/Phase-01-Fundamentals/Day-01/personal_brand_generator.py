print("=================================")
print("     Personal Brand Generator")
print("=================================")

name = input("Enter your first name: ").strip().title()
ind = input("Enter your favourite industry: ").strip().title()
word =input("Enter your favourite word: ").strip().title()
city = input("Enter your city: ").strip().title()
color = input("Enter your Favourite Color :").strip().title()
city_small = city[0:2]

print("=================================")
print("     YOUR BRAND IDENTITY")
print("=================================")

brand1 = (name+" "+ind[0:4]+" "+word)
brand2= (word+" "+name)
brand3 = ((name+" "+city))
brand4 = (name+" "+city_small)
brand5 = (name +" "+color+" "+word)

print(f"Brand Name 1: {brand1}")
print(f"Brand Name 2: {brand2}")
print(f"Brand Name 3: {brand3}")
print(f"Brand Name 4: {brand4}")
print(f"Brand Name 5: {brand5}")



print(f"Characters in Brand 1:{len(brand1)}")
print(f"Characters in Brand 2:{len(brand2)}")
print(f"Characters in Brand 3:{len(brand3)}")
print(f"Characters in Brand 4:{len(brand4)}")
print(f"Characters in Brand 5:{len(brand5)}")



print(f"Industry : {ind}")
print(f"Location: {city}")

