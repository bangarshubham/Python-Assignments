# Create one module named as Arithmetic which contains 4 functions as Add() for addition, Sub() for subtraction, Mult() for multiplication and 
# Div() for division. All functions accepts two parameters as number and perform the operation. Write on python program which call all the 4
# functions from Arithmetic module by accepting the parameters from user.

import Arithmetic

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = Arithmetic.Add(No1,No2)
    print("Addition is : ",Ans)

    Ans = Arithmetic.Sub(No1,No2)
    print("Subtraction is : ",Ans)

    Ans = Arithmetic.Mult(No1,No2)
    print("Multiplication is : ",Ans)

    Ans = Arithmetic.Div(No1,No2)
    print("Division is : ",Ans)

if __name__ == "__main__":
    main()
