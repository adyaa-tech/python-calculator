print("===== CALCULATOR =====")

def addition(num1, num2):
         return num1 + num2
def subtraction(num1, num2):
        return num1 - num2
def multiplication(num1, num2):
         return num1 * num2
def division(num1, num2):
    if num2 == 0:
        print("Cannot divide by zero")
        return num1
    else:
         return num1 / num2
result = float(input("Enter first number: "))

while True:
    print("\nChoose operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. New Calculation")
    print("6. Exit")
    choice = input("Enter your choice:")

    if choice == "1":
         num2 = float(input("Enter next number: "))
         result = addition(result,num2)
         print("Result =",result)

    elif choice == "2":
       num2 = float(input("Enter next number: "))
       result = subtraction(result,num2)
       print("Result =",result)
    elif choice == "3":
         num2 = float(input("Enter next number: "))
         result = multiplication(result,num2)
         print("Result =",result)
    elif choice == "4":
        num2 = float(input("Enter next number: "))
        result = division(result,num2)
        print("Result =",result)
    elif choice == "5":
        result = float(input("Enter first number: "))
        print("New numbers saved")
    elif choice == "6":
         print("Thank you for using Calculator")
         break
    else:
         print("Invalid choice")