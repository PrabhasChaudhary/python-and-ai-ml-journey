# Student Report Card Generator
# Ask the student for:
# - Name
# - Marks in English
# - Marks in Mathematics
# - Marks in Physics
# - Marks in Chemistry
# - Marks in Computer Science
# Calculate:
# 1. Total marks
# 2. Average marks
# 3. Percentage (assume each subject is out of 100)
# 4. Display a formatted report card.

name = input("Name:").strip().title()
eng = float(input("English:"))
math = float(input("Maths:"))
phy = float(input("Physics"))
chem = float(input("Chemistry"))
cse = float(input("Computer Science marks"))

total = eng + math + phy + chem + cse

avg = total/5
percent = (total/500)*100

print("========================================")
print("       STUDENT REPORT CARD ")
print("========================================")

print(f"Student Name: {name}")

print("-----------------------------------------")
print(" Subject                        Marks")
print("-----------------------------------------")

print(f"English                         {eng}")
print(f"Mathematics                     {math}")
print(f"Physics                         {phy}")
print(f"Chemistry                       {chem}")
print(f"Computer Science                {cse}")
print("-----------------------------------------")

print(f"Total Marks:                    {total:.0f}/500")
print(f"Average Marks:                    {avg: .2f}")
print(f"Percentage:                       {percent}%")

print("========================================")
print("            END OF REPORT")
print("========================================")