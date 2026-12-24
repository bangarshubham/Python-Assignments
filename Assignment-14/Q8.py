# Write a lambda function which accept two number and returns addtion. 

Addition = lambda No1,No2 : No1 + No2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = Addition(No1,No2)

    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()