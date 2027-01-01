# Write a program which accept N numbers from user and store it into list. Return addition of all prime numbers from
# that list . Main python  file accepts N numbers from user and pass each number to ChkPrime() function which is part
# of our user defined module named as MarvellousNum. Name of the function from main python file should be ListPrime()

# Input :  Number of elements : 11
# Input Elements : 13   5   45  7   4   56  10   34  2   5   8
# Ouput : 32 (13 + 5 + 7 + 2 + 5)

import MarvellousNum

def ListPrime(Values):
    Sum = 0
    
    for no in Values:
        Ret = MarvellousNum.ChkPrime(no)
        
        if(Ret == True):
            Sum = Sum + no

    return Sum
        

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)


    Ans = ListPrime(Data)

    print("Addition of all prime number from given list is : ",Ans)

if __name__ == "__main__":
    main()