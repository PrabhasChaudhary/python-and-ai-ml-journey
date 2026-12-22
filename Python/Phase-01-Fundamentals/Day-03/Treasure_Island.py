# Project 1: Treasure Island – Short Summary
# Objective: Build a text-based adventure game using Python conditional statements.

# Player must complete 3 stages:

# 1. Crossroad: Choose left or right.
# - Left → Continue.
# - Right → Game Over.
# 2. River: Choose swim or wait.
# - Wait → Continue.
# - Swim → Game Over.
# 3. Three Doors: Choose red, blue or yellow.
# - Yellow → Win and find treasure.
# - Red or Blue → Game Over.
# Requirements:
# - Take the player's name.
# - Use if, elif, else and nested conditions.
# - Handle invalid inputs.
# - Use .strip().lower() for choices.
# - Stop progressing when the player loses.
# - No loops, functions, lists or dictionaries.


name = input("Player Name: ").strip().title()

print("""================================
       TREASURE ISLAND
================================""")

print(f"Welcome {name}!!")

print(("You are at a crossroad.\nWhere do you want to go?\nLeft or Right"))
dxn = input("Direction: ").strip().lower()

if dxn == "left":
    print(f"You Chose {dxn}")
    print("You reached a river.\nWhat do you want to do?\nSwim or Wait")
    riv = input("River Decision: ").strip().upper()

    if riv == "WAIT":
        print(f"You chose {riv}")
        print("You reached a mysterious building.\nThree doors are waiting for you.")
        print("-RED \n-YELLOW\n-BLUE")
        door = input("Door Choice: ").strip().title()
        if door == "Yellow":
            print("""
================================
       TREASURE FOUND!
================================""")

            print(f"Congratulations {name}")
            print("YOU WIN!!!!")
        elif door =="Red" or door =="Blue":
            print("Game Over:()")
        else:
            print("Invalid Command")
    elif riv == "Swim":
        print("Game Over:()")
    else:
        print("Invalid Command")
elif dxn == "right":
    print("Game Over :()")
else:
    print("Invalid Command")
