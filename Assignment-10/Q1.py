# Write a program which accept one number and print multiplication table of that number
# Input: 4
# Output : 4,8,12,16,20,24,28,32,36,40


def main():
    No = int(input("Enter a number : "))

    for i in range(1,11,1):
        print(No * i)

if __name__ == "__main__":
    main()