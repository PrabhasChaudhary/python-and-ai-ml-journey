# Build a Python program that checks whether three given sides can form a valid triangle and then classifies the triangle.

a = float(input("Enter First Side: "))
b = float(input("Enter Second Side: "))
c = float(input("Enter third Side: "))

if a >0 and b >0 and c>0:
    if a+b>c and a+c>b and b+c>a:
        print("Valid Triangle")
        if a == b and b==c:
            print ("Equilateral Triangle")
        elif a == b or a == c or b ==c :
            print("Isosceles Triangle")
        else:
            print("Scalene Triangle")

        larg = max(a ,b ,c)
        if larg == a:
            right =(a**2 == b**2+c**2)
        elif larg == b:
            right= ( b**2 == a**2+c**2) 
        else:
            right =(c**2 == a**2+b**2)
            
        if right :
            print("Right Angled")
        else:
            print("Not Right Angled1")

    else:
        print("Invalid Triangle")
else: 
    print("all side lengths must be positive")

