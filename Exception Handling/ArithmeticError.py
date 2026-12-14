try:
    num1 = input("Enter first number : ")
    num2 = int(input("Enter second number"))
    result = num1 / num2

except ArithmeticError:
    print("Arithmetic problem.")



except:
    print("Something went wrong!")