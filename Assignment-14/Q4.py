# Write a lambda function which accept two numbers and returns minimum number

minimum = lambda Value1,Value2 : min(Value1,Value2)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = minimum(No1,No2)

    print("Minimum number is : ",Ans)

if __name__ == "__main__":
    main()