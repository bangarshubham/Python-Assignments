# Write a program which contains one function ChkGreater() that accept two numbers and prints the greater number
# Input : 10 , 20 
# Output : 20 is greater

def ChkGreater():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    if(No1 > No2):
        print(No1 ,"is greater")
    
    if(No1 < No2):
        print(No2 ,"is greater")


def main():
    ChkGreater()


if __name__ == "__main__":
    main()