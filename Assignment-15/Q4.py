# Write a lambda function using reduce() which accept list of numbers and returns the addition of all elements.
from functools import reduce

listOfAdd = lambda No1,No2 : No1 + No2

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
       no = int(input())
       Data.append(no)

    ResultData = reduce(listOfAdd,Data)

    print("Addition of all elements is : ",ResultData)

   
if __name__ == "__main__":
    main()