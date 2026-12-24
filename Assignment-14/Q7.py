# Write a lambda function which accept one number and returns True if divisible by 5

ChkDivisble = lambda No : (No % 5 == 0)


def main():
    No = int(input("Enter number : "))

    Ans = ChkDivisble(No)

    if(Ans == True):
        print("Number divisible by 5")
    else:
        print("Number not divisible by 5")

if __name__ == "__main__":
    main()