# Write a program which accept number from user and print that number of "*" on screen.
# Input : 5         output : * * * * *

def main():
    No = int(input("Enter a number : "))

    for i in range(No):
        print("*",end=" ")

if __name__ == "__main__":
    main()