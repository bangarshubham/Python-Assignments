# Write a program which accept one number and print reverse of that number.
# Input : 123
# Output : 321

def main():
    No = int(input("Enter a number : "))

    rev = 0

    while(No > 0):
        digit = No % 10
        rev = rev * 10 + digit    
        No = No // 10

    print("Reverse number is : ",rev)
    
if __name__ == "__main__":
    main()