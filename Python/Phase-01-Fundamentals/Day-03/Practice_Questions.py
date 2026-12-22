# Easy – 3 Questions

# Q1. Positive, Negative or Zero
# Take a number and determine whether it is positive, negative or zero.

# a = int(input("Enter A number"))

# if a>0:
#     print("Postive")
# elif a<0:
#     print("Negative")
# else:
#     print("Zero")        


# Q2. Even or Odd
# Take an integer and determine whether it is even or odd.

# a = int(input("Enter A NUMBER"))

# if a%2==0:
#     print("even")
# else:
#     print("odd")


# Q3. Largest of Two Numbers
# Take two numbers and print the largest. Also handle equal numbers.

# a = int(input("Enter a number"))
# b = int(input("Enter 2nd number"))

# print(a if a>b else (b if b!=a else "equal"))

# q4.Create a Python program that takes a student's marks and assigns a grade.
# 1. Input
# Take marks from the user (float).
# 2. Grading Criteria
# Marks	Grade
# 90–100	A+
# 80–89.99	A
# 70–79.99	B
# 60–69.99	C
# Below 60	Fail
# 3. Additional Condition
# Handle invalid marks:
# - Marks below 0 → Invalid marks.
# - Marks above 100 → Invalid marks.

# marks = float(input("Enter MARKS"))

# if (marks >= 90 and marks <=100):
#     print("A+")
# elif (marks >=80):
#     print("A")
# elif marks >=70:
#     print("B")
# elif marks >=60 :
#     print("C")
# elif (marks <60):
#     print("Fail")
# else:
#     print("INALID MARKS")