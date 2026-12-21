# Write a program which accept one number and print factorial of that number
# Input : 5
# Output : 120

def Factorial(Value):
    Result = 1

    for i in range(1,Value + 1):
        Result = Result * i

    return Result


def main():
    No = int(input("Enter a number : "))

    Fact = Factorial(No)
    
    print("Factorial of given number is : ",Fact)

if __name__ == "__main__":
    main()