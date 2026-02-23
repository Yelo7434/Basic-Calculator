#Basic Calculator (Add/Subtract/Multiply/Divide/Modulus/Power(Exponents)/Reciprocal/Root)
import sys

def addition():
    add = (print ("---------------------ADDITION-------------------------"))
    a = float (input ("Enter your first number: "))
    b = float (input ("Enter your second number: "))
    c = a + b
    print(str("Solution: ") + str(a) + " + " + str(b) + " = " + str(c))

def subtraction():
    minus = (print ("---------------------SUBTRACTION-------------------------"))
    a = float (input ("Enter your first number: "))
    b = float (input ("Enter your second number: "))
    c = a - b
    print(str("Solution: ") + str(a) + " - " + str(b) + " = " + str(c))

def multiplication():
    multi = (print ("---------------------MULTIPLICATION-------------------------"))
    a = float (input ("Enter your first number: "))
    b = float (input ("Enter your second number: "))
    c = a * b
    print(str("Solution: ") + str(a) + " * " + str(b) + " = " + str(c))

def division():
    divide = (print ("-----------------------DIVISION-----------------------------"))
    a = float (input ("Enter your first number: "))
    b = float (input ("Enter your second number: "))
    if b == 0:
      print ("Error: Division by zero is not allowed.")
    else:
     c = a / b
     print(str("Solution: ") + str(a) + "÷" + str(b) + " = " + str(c))

def modulus():
    remainder = (print ("-----------------------MODULUS-----------------------------"))
    a = float (input ("Enter your first number: "))
    b = float (input ("Enter your second number: "))
    c = a % b
    print(str("Solution: ") + str(a) + "%" + str(b) + " = " + str (c))

def power():
    exponent = (print ("-------------------POWER(EXPONENTS)------------------------"))
    base = float (input ("Enter your base number: "))
    exponent = float (input ("Enter your exponent: "))
    c = base ** exponent
    print(str("Solution: ") + str(base) + "^" + str(exponent) + "=" + str(c))

def reciprocal():
    print ("---------------------RECIPROCAL-------------------------")
    number = float(input("Enter a number to find its reciprocal: "))
    if number == 0:
        print("Error: Cannot find reciprocal of zero.")
    else:
        result = 1 / number
        print("Solution: 1/" + str(number) + " = " + str(result))

def root():
    squareroot = (print("---------------------SQUARE ROOT-------------------------"))
    radicand = float (input ("Enter radicand number: "))
    if radicand < 0:
     print("Error: Cannot take the square root of a negative number.")
    else:
      result = radicand ** 0.5
      print(str("Solution: ") + "√" + str(radicand) + "=" + str(result))

print ("")
intro = (input ("Welcome to BASIC CALCULATOR! Want to start your operations? Type in (Yes/No): "))
print("")
if intro == "Yes" or "yes":
    print ("Great! Let's get started.")
elif intro == "No" or "no":
    print("Ok. Goodbye!")
    sys.exit()
else:
    print("Sorry, Please try again.")
    sys.exit()

#Loop
while True:
    print("------------------------------------Available operations:------------------------------------------------")
    print("Addition | Subtraction | Multiplication | Division | Modulus | Power(Exponent) | Reciprocal | Square Root")
    print ("")
    operation = input("Choose your operation: ").strip().lower()
    if operation in ("add", "Add", "Addition", "addition"):
        addition()
    elif operation in ("subtract", "Subtract", "Subtraction", "subtraction"):
        subtraction()
    elif operation in ("multiply", "Multipy", "Multiplication", "multiplication"):
        multiplication()
    elif operation in ("divide", "Divide", "Division", "division"):
        division()
    elif operation in ("modulus", "Modulus"):
        modulus()
    elif operation in ("power", "Power", "Exponent", "exponent", "Power(Exponent)", "power(exponent)"):
        power()
    elif operation in ("reciprocal", "Reciprocal"):
        reciprocal()
    elif operation in ("root", "Root", "square root", "Square Root", "squareroot"):
        root()
    else:
         print ("Invalid operation. Please try again.")

    again = input("Do you want to perform another operation? (Yes/No): ").strip().lower()
    if again in ("No", "no"):
        print("Thanks for using BASIC CALCULATOR. Goodbye!")
        sys.exit()