# Write a program which accept one number from user and return its factorial.
# Input : 5     Output : 120 

def Factorial(No):
    Result = 1

    for i in range(No,1,-1):
        Result = i * Result

    return Result

def main():
    No = int(input("Enter a number : "))
    
    Ans = Factorial(No)
    print("Factorial is : ",Ans)

if __name__ == "__main__":
    main()