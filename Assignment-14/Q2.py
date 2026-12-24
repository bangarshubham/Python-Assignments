# Write a lambda function which accept one number and returns cube of that number

cube = lambda Value : Value * Value * Value

def main():
    No = int(input("Enter a number : "))

    Ans = cube(No)

    print("Cube of given number is : ",Ans)

if __name__ == "__main__":
    main()