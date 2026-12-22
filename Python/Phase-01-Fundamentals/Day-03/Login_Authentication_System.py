# Create a simple login system using Python conditional statements.

user = input("Enter Username:")
pas = input("Enter Password:")

if user == "admin":
    if pas == "python123":
        print("Login Successfull")
    else:
        print("Invaild Password")
elif pas == "python123":
    print("Invalid Username")
else:
    print("Invalid Username and Password")
