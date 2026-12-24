# Write a lambda function which accept two number and returns multiplication.

Multiplication = lambda No1,No2 : No1 * No2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = Multiplication(No1,No2)

    print("Multiplication is : ",Ans)

if __name__ == "__main__":
    main()