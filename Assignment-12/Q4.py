# Write a program which accept one number and prints that many numbers starting from 1.
# Input : 5
# Output : 1,2,3,4,5

def main():
    No = int(input("Enter a number : "))

    for i in range(1, No + 1):
        print(i)

if __name__ == "__main__":
    main()