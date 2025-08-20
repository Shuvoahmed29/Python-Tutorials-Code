"""
# If Statements
a = 10
b = 20
if a>b:
    print("a is grater than b")
    print("hi")
# else Statements
else:
    print("a is less than b")
    print("hello")
"""


"""
# Else If (Elif) Statements
mark = 60
if mark>=80:
    print("A+")
elif mark>=70:
    print("A")
elif mark>=60:
    print("A-")
else:
    print("F")
"""

"""
# Nested If Statements
mark = 100
if mark>=80:
    print("A+")
    if mark>=95:
        print("Very Very Good")
    elif mark>=90:
        print("Very Good")
    else:
        print("Good")
elif mark>=70:
    print("A")
elif mark>=60:
    print("A-")
else:
    print("F")
"""
# mark = 56
# print("A+") if mark>=80 else print("F")


"""
mark = 56
if mark>=80: print("A+")
elif mark>=70: print("A")
else: print("F")
"""

# Basic Calculator
print("Enter 1 for add two number")
print("Enter 2 for sub two number")
print("Enter 3 for mul two number")
print("Enter 4 for div two number")

choice = int(input("\nEnter your choice: "))

if choice==1 or choice==2 or choice==3 or choice==4:
    num1 = float(input("\nEnter first number : "))
    num2 = float(input("\nEnter Second number : "))

    if choice==1:
        sum = num1+num2
        print("Addition Result is: ",sum)

    if choice==2:
        sub = num1-num2
        print("Substraction Result is: ",sub)

    if choice==3:
        mul = num1*num2
        print("Multiplication Result is: ",mul)

    if choice==4:
        div = num1/num2
        print("Division Result is: ",div)

else:
    print("Invalid Input!")
