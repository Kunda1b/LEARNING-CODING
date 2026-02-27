# This program make a simple calculator that can Add, Suntract, Multiply, And Divide using functions

# Define functions
"""def add(x, y):
    plus = x + y
    return plus


def subtract(x, y):
    minus = x - y
    return minus

def multiply(x, y):
    times = x * y
    return times

def divide(x, y):
    into = x / y
    return into"""
  
def calculate(choice, x, y):


while True:
 

 print("Select operation.")
 print("1.Add")
 print("2.Subtract")
 print("3.Multiply")
 print("4.Divide")

 choice = int(input("Enter your choice(1/2/3/4):"))

 num1 = int(input("Enter first number: "))
 num2 = int(input("Enter second number: "))

 if choice == 1:
    print(num1, "+", num2, "=", add(num1, num2))

 elif choice == 2:
    print(num1, "-", num2, "=", subtract(num1, num2))

 elif choice == 3:
    print(num1, "*", num2, "=", multiply(num1, num2))

 elif choice == 4:
    print(num1, "/", num2, "=", divide(num1, num2))

 else:
    print("invalid input")

 again = input("Do you want to continue?(yes/no): ").lower()
 if again != "yes":
    print("Goodbye!")
    break