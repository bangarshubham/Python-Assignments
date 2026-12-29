# Write a program which accept one number form user and return addition of its factors
# Input : 12    Output : 16 (1+2+3+4+6)

def FactAddition(No):
    Result = 0

    for i in range(1,No):
        if(No % i == 0):
            Result = Result + i
    
    return Result

def main():
    No = int(input("Enter a number : "))

    Ans = FactAddition(No)
    print("Addition of its factors is : ",Ans)


if __name__ == "__main__":
    main()