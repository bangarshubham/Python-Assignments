# Write a lambda function which accept two numbers and returns maximum number

maximum = lambda Value1,Value2 : max(Value1,Value2)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = maximum(No1,No2)

    print("Maximum number is : ",Ans)

if __name__ == "__main__":
    main()