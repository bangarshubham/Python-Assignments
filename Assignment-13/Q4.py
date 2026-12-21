# Write a program which accept one number and prints binary equivalent.

def main():
    No = int(input("Enter a number : "))

    binary = ""

    while(No > 0):
        reminder = No % 2
        binary = str(reminder) + binary
        No = No // 2

    print("Binary equivalent is : ",binary)

if __name__ == "__main__":
    main()