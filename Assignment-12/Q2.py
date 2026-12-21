# Write a program which accept one number and prints its factors.
# Input : 12
# Output : 1,2,3,4,6,12

def main():
    No = int(input("Enter a number : "))

    for i in range(1,No + 1):
        if(No % i == 0):
            print(i)

if __name__ == "__main__":
    main()

