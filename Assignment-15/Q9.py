# Write a lambda function using reduce() which accept a list of numbers and returns the product of all elements .
from functools import reduce

ChkDivisible = lambda X, Y : X * Y

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))
    
    print("Enter the elements : ")
    
    for i in range(Size):
        no = int(input())
        Data.append(no)
    
    ResultData = reduce(ChkDivisible,Data)

    print("Product of all elements is : ", ResultData)

if __name__ == "__main__":
    main()