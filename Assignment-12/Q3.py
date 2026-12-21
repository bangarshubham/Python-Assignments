# Write a program which accept two numbers and print addition, subtraction, multiplication and division.

def Addition(No1,No2):
    return No1 + No2

def Subtraction(No1,No2):
    return No1 - No2

def Multiplication(No1,No2):
    return No1 * No2

def Division(No1,No2):
    return No1 / No2

def main():
    No1 = int(input("Enter a first number : "))
    No2 = int(input("Enter a second number : "))

    Ans = Addition(No1,No2)
    print("Addition of two number is : ",Ans)

    Ans = Subtraction(No1,No2)
    print("Subtraction of two number is : ",Ans)

    Ans = Multiplication(No1,No2)
    print("Multiplication of two number is : ",Ans)

    Ans = Division(No1,No2)
    print("Division of two number is : ",Ans)

if __name__ == "__main__":
    main()

