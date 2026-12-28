# Write a program which contains one function named as ChkNum() which accept one parameter as number . If the number is even 
# it should display "Even number" otherwise display "Odd number on console".


def ChkNum(No):
    if(No % 2 == 0):
        print("Even number")
    else:
        print("Odd number")

def main():
    No = int(input("Enter number : "))
    ChkNum(No)

if __name__ == "__main__":
    main()