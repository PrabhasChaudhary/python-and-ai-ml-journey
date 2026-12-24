# Random Team Selection System
# Requirements:
# 1. Randomly shuffle all participants.
# 2. Divide them into 2 teams of 4 students each.
# 3. Display both teams separately.
# 4. Display the remaining participants (if any).
# 5. Ensure no participant appears twice.
# Concepts: random.shuffle(), list slicing, len().

import random
participants = [ "Aman", "Rahul", "Rohit", "Karan","Varun", "Mohit", "Arjun", "Vishal"]

random.shuffle(participants)
team1 = participants[:4]
team2 = participants[4:]
remaining = participants[8:]
print(f"Team 1: {team1}")
print(f"Team 2: {team2}")
print(f"Remainng participants: {remaining}")


