# Write a program which accept two numbers and print addition, subtraction, multiplication and division.

import Arithmatic

def main():
    No1 = int(input("Enter a first number : "))
    No2 = int(input("Enter a second number : "))

    Ans = Arithmatic.Addition(No1,No2)
    print("Addition of two number is : ",Ans)

    Ans = Arithmatic.Subtraction(No1,No2)
    print("Subtraction of two number is : ",Ans)

    Ans = Arithmatic.Multiplication(No1,No2)
    print("Multiplication of two number is : ",Ans)

    Ans = Arithmatic.Division(No1,No2)
    print("Division of two number is : ",Ans)

if __name__ == "__main__":
    main()

