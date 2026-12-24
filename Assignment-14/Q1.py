# Write a lambda function which accept one number and returns square of that number


square = lambda Value : Value * Value

def main():
    No = int(input("Enter a number : "))

    Ans = square(No)

    print("Square of given number is : ",Ans)

if __name__ == "__main__":
    main()