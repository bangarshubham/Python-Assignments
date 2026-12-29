# Write a program which accept one number and display below pattern
# Input : 5
# Output : 1 2 3 4 5
#          1 2 3 4 5
#          1 2 3 4 5
#          1 2 3 4 5
#          1 2 3 4 5

def main():
    No = int(input("Enter a number :"))

    for i in range(0,No,1):
        for j in range(1,No+1,1):
            print(j,end=" ")
        print(end="\n")
    

if __name__ == "__main__":
    main()