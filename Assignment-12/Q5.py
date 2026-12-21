# Write a program which accept one number and prints that many number in reverse orders.
# Input : 5
# Output : 5,4,3,2,1

def main():
    No = int(input("Enter a number : "))

    for i in range(No, 0 , -1):
        print(i)

if __name__ == "__main__":
    main()