# Write a lambda function which accept three numbers and returns largest number

LargestNo = lambda No1,No2,No3 : max(No1,No2,No3)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))

    Ans = LargestNo(No1,No2,No3)

    print("Largest number is : ",Ans)

if __name__ == "__main__":
    main()