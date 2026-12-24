# Write a lambda function which accept one number and returns True if number is odd otherwise False

ChkOdd = lambda No : (No % 2 != 0)

def main():
    No = int(input("Enter number : "))

    Ans = ChkOdd(No)

    if(Ans == True):
        print("Number is odd")
    else:
        print("Number is even")

if __name__ == "__main__":
    main()