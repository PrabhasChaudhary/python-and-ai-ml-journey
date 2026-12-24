

# Function	                Purpose	                              Example
# random.randint(a,b)	    Random integer including endpoints	     randint(1,6)
# random.choice(list)  	Select one random element           	 choice(names)
# random.shuffle(list)	Randomly rearrange list	                 shuffle(names)
# random.random()	        Random float from 0 to less than 1	        random()


# - choice() → Returns one random element.
# - shuffle() → Changes the order of the original list.
# - shuffle() returns None, so don't write students = random.shuffle(students).

# Q1. Random Number Generator
# Generate a random integer between 1 and 100 and display it.
# Q2. Random Team Selector
# Create a list of 5 player names and randomly select one captain.
# Q3. Random Team Arrangement
# Create a list of 8 player names, shuffle their order and display the new arrangement. Make sure the original list is shuffled using random.shuffle().

# import random 
# res = random.randint(1,100)
# print(res)

# import random 
# l =["Win","Loss","Draw","Pentality"]
# print(random.choice(l))

# import random 
# l =["Win","Loss","Draw","Pentality"]
# print(l)
# random.shuffle(l)
# print(l)

# import random 
# res = random.random()
# print(res)