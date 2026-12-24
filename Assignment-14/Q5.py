# Write a lambda function which accept one number and returns True if number is even otherwise False

ChkEven = lambda No : (No % 2 == 0)

def main():
    No = int(input("Enter number : "))

    Ans = ChkEven(No)

    if(Ans == True):
        print("Number is even")
    else:
        print("Number is odd")

if __name__ == "__main__":
    main()