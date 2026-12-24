# Write a lambda function using reduce() which accept list of numbers and returns minimum elements.
from functools import reduce

MinimumNo = lambda X,Y : min(X,Y)


def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    ResultData = reduce(MinimumNo,Data)

    print("Minimum number is : ",ResultData)

if __name__ == "__main__":
    main()