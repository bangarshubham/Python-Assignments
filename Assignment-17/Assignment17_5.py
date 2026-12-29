# Write a program which accept one number for user and check whether number is prime or not
# Input : 5 Output : It is Prime Number

def ChkPrime(Value):
    Fact = 0

    for i in range(1,Value + 1):
        if(Value % i == 0):
            Fact = Fact + 1

    if((Value % 1 == 0) and (Fact <= 2)):
        return True
    else:
        return False
        
def main(): 
    No = int(input("Enter a number : "))

    if(No <= 1):
        print("Number should be natural and greater than 1")
        return
    
    Ans = ChkPrime(No)

    if(Ans == True):
        print("It is Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()