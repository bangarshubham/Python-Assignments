# Write a program which accept one number and print sum of first N natural numbers.
# Input : 5
# Ouptut : 15 


def Summation(Value):
    Result = 0

    for i in range(1,Value + 1):
        Result = Result + i

    return Result


def main():
    No = int(input("Enter a number : "))

    Sum = Summation(No)
    
    print("Sum of first N natural number is : ",Sum)

if __name__ == "__main__":
    main()