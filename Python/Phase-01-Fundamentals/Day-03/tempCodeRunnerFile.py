print("Player registration")
name = input("Player Name: ").strip().title()
age = int(input("Player age:"))

print("""================================
       MYSTERY ADVENTURE
================================""")

print(f"Welcome {name}")

health = 100
score = 0
game = False

if age >= 18:

  while not game:
    can_conti =False 
    path = input("Choose your path\n Forest\nMountain\nRiver").strip().lower()

    if path == "forest":
        print("Path Selected : Forest")
       
        action = input("Fight the monster or Run Away").strip().lower()
      
        if action =="fight":
            health -=30
            score +=50
            print(f"You fought the monster!\nHealth remaining: {health} \nScore: {score}")
           
            can_conti =True
        
        elif action == "run":
            health -=10
            score +=20
            print(f"You Ran Away :o\nHealth remaining: {health} \nScore: {score}")
        
            can_conti = True
        
        else:
            print("Invalid Input") 
    
    elif path == "mountain":
        print("Path Selected : Mountain")

        adventure = input("Explore Cave or Escape").strip().lower()

        if adventure == "explore" or adventure =="explore cave":
            score +=20
            print(f"You explored the Cave!! \nHealth remaining: {health} \nScore: {score}")
           
            can_conti =True
        
        elif adventure =="escape":
            print("Game Over")
            game = True
       
        else:
            print("Invalid Choice")

    elif path == "river":
        print("You entered the river. Game Over!")
        game = True

    else:
        print("Invalid Choice")

    if can_conti:
       
        if health >0 :
         
            print("You discovered the treasure chest!")
            while True:
                finaly =input("Do you want to open the treasure chest? (yes/no)").strip().lower()
                if finaly =="yes":
                    score+=100
                    print(f"You Opened the Treasure Chest!! \nFinal Health: {health} \nFinal Score: {score}")  
                    game = True 
                    break

                elif finaly =="no":
                    print(f"Treasure Chest Closed!! \nFinal Health : {health} \n Final Score: {score}")
                    game = True
                    break
                
                else:
                    print("Invalid choice! Enter yes or no.")
        else:
            print("Game Over")  
            game = True  

elif age>0 and age < 18:
    print("Entry denied!! \nPlayer must be 18 or above to Play. :( SORRY!!!)")
else:
    print("Invalid Input")