# Write a program which accept number from user and return addition of digits in that number.
# Input : 5187934   Output : 37

def DigitAddition(No):
    Result = 0

    while(No != 0):
        digit = No % 10
        Result = Result + digit
        No = No // 10
        
    return Result


def main():
    No = int(input("Enter a number : "))

    Ans = DigitAddition(No)
    print("Addition of digit is : ",Ans)

if __name__ == "__main__":
    main()