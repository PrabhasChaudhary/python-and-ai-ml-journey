# Project 1: Band Name Generator
print("WELCOME TO BAND Name Generator!!")
city =input("Enter Your City name:\n")
pet = input("Enter Your Pet name:\n")
music = input("Enter Your Music name:\n")

band_name = (city.strip()+" "+pet.strip()+" "+music.strip()).title()

print(f"Your band name could be: {band_name}")