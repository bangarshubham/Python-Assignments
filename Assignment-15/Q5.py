# Write a lambda function using reduce() which accept list of numbers and returns maximum elements.
from functools import reduce

MaximumNo = lambda X,Y : max(X,Y)


def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    ResultData = reduce(MaximumNo,Data)

    print("Maximum number is : ",ResultData)

if __name__ == "__main__":
    main()