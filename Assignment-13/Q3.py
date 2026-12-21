# Write a program which accept one number and checks whether it is perfect number or not.
# Input : 6
# Output : Perfect Number

def ChkPerfect(Value):
    Sum = 0

    for i in range(1, Value):
        if(Value % i == 0):
            Sum = Sum + i

    if(Value == Sum):
        return True
    else:
        return False


def main():
    No = int(input("Enter a number : "))

    Ans = ChkPerfect(No)

    if(Ans == True):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()