# Build a Rock Paper Scissors Tournament System where a player competes against the computer over multiple rounds.

import random 

name = input("Enter Players Name").strip().title()
n = int(input("Enter How many rounds to Play"))

choice = ["rock","paper","scissors"]

player_score = 0
computer_score = 0
draw =0

round_nu = 1

if n < 3 or n > 10:
    print("Enter rounds between 3 and 10")
else:

    while n>0:

        player_choice = input("Enter your Choice (Rock/Paper/Scissors:)").strip().lower()

        if player_choice not in choice :
            print("\nInvalid Choice!!")
            print("Please Enter Rock, Paper or Scissors.")

        else:
            computer_choice = random.choice(choice)

            print(f"\n----------- ROUND {round_nu} RESULT -----------")
            print(f"Your Choice:     {player_choice.title()}")
            print(f"Computer Choice: {computer_choice.title()}")
            if player_choice == computer_choice:
                print("\nIt's a Draw!")
                draw +=1
            elif ((player_choice == "rock") and (computer_choice=="scissors") or 
                  (player_choice =="paper") and (computer_choice=="rock" ) or
                    (player_choice=="scissors")and(computer_choice=="paper")):
                print(f"\n{player_choice.title()} beats {computer_choice.title()}!")
                player_score +=1
            else:
                print(f"\n{computer_choice.title()} beats {player_choice.title()}!")
                computer_score +=1
            round_nu +=1
            n -=1

    if(player_score>computer_score):
        print(f"{name} Wins with {player_score}-{computer_score}")
    elif(player_score<computer_score):
        print(f"Computer Wins with {computer_score}-{player_score}")
    else:
        print("Its A Draw")

print("\n---------- SCOREBOARD ----------")
print(f"{name}: {player_score}")
print(f"Computer: {computer_score}")
print(f"Draws: {draw}")