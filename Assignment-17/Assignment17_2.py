# Write a program which accept one number and display below pattern.
# Input : 5 
# Output :  * * * * *
#           * * * * *
#           * * * * *
#           * * * * *
#           * * * * *


def main():
    No = int(input("Enter a number :"))

    for i in range(0,No,1):
        for j in range(0,No,1):
            print("*",end=" ")
        print(end="\n")
    

if __name__ == "__main__":
    main()