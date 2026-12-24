# 1. Problem statement
# Create a Python game where the user plays Rock Paper Scissors against the computer.
# Remember: Rock beats Scissors, Scissors beats Paper, Paper beats Rock.

# 3. Program requirements
# Your program must:
# 1. Display a welcome message.
# 2. Store three choices in a list.
# 3. Take the player's choice as input.
# 4. Convert input to lowercase and remove extra spaces.
# 5. Validate the player's choice.
# 6. Use random.choice() to generate the computer's choice.
# 7. Display both choices.
# 8. Determine the winner using conditional statements.
# 9. Display Player Wins, Computer Wins or Draw.

# import random
# choice = input("Enter your Choice:").strip().lower()

# print("""================================
#       ROCK PAPER SCISSORS
# ================================""")

# premise =["rock","paper","scissors"]
# print(f"Your Choice:{choice}")
# comp = random.choice(premise)
# print(f"Computer Choice: {comp}")
# if choice == "rock":
#     if comp =="scissors":
#         print("Player Wins")
#     elif comp =="paper":
#         print("Compter Wins")
#     else:
#         print("Draw")
# elif choice == "paper":
#     if comp == "rock":
#         print("Player wins")
#     elif comp == "scissors":
#         print("Computer wins")
#     else :
#         print("Draw")
# elif choice == "scissors":
#     if comp == "paper":
#         print("Player Wins")
#     elif comp == "rock":
#         print("Computer Wins")
#     else:
#         print("Draw")
# else:
#     print("Invalid Choice")


import random

print("""========================================
          ROCK PAPER SCISSORS
========================================""")

choices = ["rock", "paper", "scissors"]

player_choice = input(
    "Enter your choice (Rock/Paper/Scissors): "
).strip().lower()

# Step 1: Validate player input
if player_choice not in choices:
    print("\nInvalid Choice!")
    print("Please enter rock, paper or scissors.")

else:
    # Step 2: Generate computer choice
    computer_choice = random.choice(choices)

    print("\n----------- GAME RESULT -----------")
    print(f"Your Choice:     {player_choice.title()}")
    print(f"Computer Choice: {computer_choice.title()}")

    # Step 3: Determine winner
    if player_choice == computer_choice:
        print("\nIt's a Draw!")

    elif (
        (player_choice == "rock" and computer_choice == "scissors")
        or
        (player_choice == "paper" and computer_choice == "rock")
        or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        print(f"\n{player_choice.title()} beats {computer_choice.title()}!")
        print("Congratulations! YOU WIN!")

    else:
        print(f"\n{computer_choice.title()} beats {player_choice.title()}!")
        print("COMPUTER WINS!")

    print("----------------------------------")
