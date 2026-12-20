# Problem Statement
# Create a Python program that calculates a person's Body Mass Index (BMI).
# Step 1: Take User Input
# Ask the user for:
# 1. Name
# 2. Weight in kilograms (kg)
# 3. Height in metres (m)
# Step 2: Calculate BMI
# Formula:
# BMI = frac{Weight}{Height^2}

name = input("Name:").strip().title()
weight = float(input("Weight (kg): "))
height =float(input("Height (m): "))

print("""================================
          BMI CALCULATOR
================================""")

bmi = weight/(height**2)

print(f"Name: {name}")
print(f"Weight: {weight:.0f}kg")
print(f"Height: {height}m")

print(f"Your BMI: {bmi:.2f}")