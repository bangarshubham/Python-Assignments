# Write a program which accept one number and prints count of digits in that number.
# Input : 7521
# Output : 4

def main():
    No = int(input("Enter a number : "))

    Count = 0

    while(No > 0):
        No = No // 10
        Count = Count + 1

    print("Digit Count is : ", Count)

if __name__ == "__main__":
    main()