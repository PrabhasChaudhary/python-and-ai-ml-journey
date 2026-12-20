# print("Hello World")
# print("I am learning Python")
# print("welcome")
# print(100)
# a=4
# print(a)
# print("My age is",22)

# name = "Prabhas"
# age = 22
# print(name, age)

# print("python","Java","c++",sep = "|")

# print("hello",end=" ")
# print("world")

# print("hello\nworld")
# print("name=\tPrabhas")
# print("name=\"Prabhas\"")

# Checking data types with type()

# a = 50 
# b = 3.1415
# c = "Prabhas"
# d = True
# e = None

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))

#  The input() function:

# name = input()
# print(name)

# name = input("Enter you name: ")
# print("Hello",name)

# Taking integer input()

# age = int(input("enter yor age:"))

# print("Your age is ",age);
# print(type(age))

# taking float input()

# weight = float(input("Enter you weight:"))
# print("Your desired weight is",weight)

# a = int(input("enter ur age"))
# a = str(a)

# print(a[-1])

# String slicing string[start,end]

# name = input("Enter ur name ")
# print(name[0:2])
# print(name[:3])
# print(name[3:])

# print(name.upper())
# print(name.lower())
# print(name.title())
# print(name.capitalize())
# print(name.replace("prabhas","chaudhary"))
# print(name.count('a'))
# print(name.find("is"))

# name = "prabhas"
# name = "j" + name[1:]
# print(name)

# age = 22 
# height = 156.5

# print(f"My age is {age} and ur height is {height}")

# a = 10
# b = 20
# print(f"Sum = {a+b}")

# price = 99.9876
# print(f"Price = {price: .2f}")

# Part B – Python Coding Practice
# Let's combine today's concepts.
# Program 1: Personal information

# name = input("Enter you name: ")
# age = int(input("Enter you age:"))
# city = input("Enter your city")

# print("\n---- PROFILE ----")
# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"CITY: {city}")

# Program 2: Age calculator

# Dob = int(input("Enter Your Date of Birth: "))
# age = 2026 - Dob
# print(f"Current Age: {age}")

# Program 3: Simple calculator
# num1 = int(input("Enter First number:"))
# num2 = int(input("Enter Second number:"))

# print(f"Sum = {num1+num2}")
# print(f"Subtraction = {num1-num2}")
# print(f"Multiplication: {num1*num2}")

# Q1. Personal Profile Generator

# name = input("Enter Your Full Name:").strip().title()
# age = int(input("Enter Your Age:"))
# city = input("Enter Your City:").strip().title()
# lang = input("Enter Your Favourite Programming Language:").strip().title()

# print("=============================")
# print("       PERSONAL PROFILE")
# print("=============================")

# print(f"Name : {name}")
# print(f"Age: {age}")
# print(f"City: {city}")
# print(f"Favourite Language: {lang}")

# print("===============================")

# Q2. Rectangle Calculator

# length = float(input("Enter length:"))
# width = float(input("Enter width:"))
# area = float(length*width)
# perimeter = float(2*(length+width))
# print(f"Area: {area}")
# print(f"Perimeter: {perimeter}")

# Q3. Temperature Converter
# Create a Celsius-to-Fahrenheit converter.

# cel = float(input("Enter temperature in Celsius: "))
# farh = float(cel*9/5)+32
# print(f"Temperature in Fahrenheit: {farh: .2f}")


# Medium – 4 Questions
# Q4. Salary Calculator
# Ask the user for their basic salary.

# Calculate:
# - HRA = 20% of basic salary
# - DA = 10% of basic salary
# - Gross Salary = Basic Salary + HRA + DA
# Display a salary breakdown.

# sal = int(input("Enter Basic Salary:"))
# hra = int(20/100 * sal)
# da = int(10/100 * sal)
# gss = sal + hra + da

# print(f"Basic Salary: {sal}")
# print(f"HRA: {hra}")
# print(f"DA: {da}")
# print(f"Gross Salary: {gss}")

# Q5. Shopping Bill Generator
# Ask the user for:
# 1. Product name
# 2. Product price
# 3. Quantity
# Calculate the total bill.

# pro = input("Product:").strip().title()
# price = float(input("Price:"))
# qnt = int(input("Quantity"))
# tot = (price*qnt)

# print("================================")
# print("          SHOPPING BILL  ")
# print("================================")
# print(f"Product: {pro}")
# print(f"Price: ₹{price}")
# print(f"Quantity: {qnt}")
# print(f"Total Amount: ₹{tot}")

# Q6. String Analyzer
# Ask the user to enter a sentence.

# Display:
# 1. Total number of characters
# 2. Uppercase version
# 3. Lowercase version
# 4. First character
# 5. Last character
# 6. First five characters
# 7. Last five characters

# sent = input("Enter a sentence:").strip()

# print(f"Characters: {len(str)}")
# print(f"Uppercase: {sent.upper()}")
# print(f"Lowercase: {sent.lower()}")
# print(f"First Character: {sent[0]}")
# print(f"Last Character: {sent[-1]}")
# print(f"First Five: {sent[0:5]}")
# print(f"Last Five: {sent[-5:]}")

# q7.Age in Days Calculator
# Ask the user for their current age.

# Calculate an approximate number of days they have lived.

# Assume:
# - 1 year = 365 days

# age = int(input("Enter your age:"))

# live = age * 365

# print(f"Your age in years: {age}")
# print(f"Approximate Days lived: {live}")

# Hard – 3 Questions
# Q8. Student Report Card Generator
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