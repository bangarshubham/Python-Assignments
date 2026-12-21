# Write a program which accept one number and checks whether it is divisible by 3 and 5
# Input : 5
# Ouptut : Divisible by 3 and 5

def ChkDivisible(Value):
    if((Value % 3 == 0) and (Value % 5 == 0)):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number : "))

    Ans = ChkDivisible(No)

    if(Ans == True):
        print("Number are Divisble by 3 and 5")
    else:
        print("Number not Divisble by 3 and 5")

if __name__ == "__main__":
    main()