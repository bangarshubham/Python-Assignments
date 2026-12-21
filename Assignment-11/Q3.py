# Write a program which accept one number and print sum of digits.
# Input : 123
# Output : 6

def main():
    No = int(input("Enter a number : "))

    Sum = 0

    while(No > 0):
        digit = No % 10
        Sum = Sum + digit
        No = No // 10

    print("Sum of digits is : ",Sum)    

if __name__ == "__main__":
    main()