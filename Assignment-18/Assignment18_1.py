# Write a program which accept N numbers from user and store it into List. Return addition of all elements from that List.
# Input : Number of elements : 6
# Input Elements : 13 5 45 7 4 56
# Output : 130

def AdditionOfList(Data):
    Result = 0
    for no in Data:
        Result = Result + no

    return Result

def main():
    Size = int(input("Enter the number of elements : "))

    Data = list()

    print("Enter the elements : ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = AdditionOfList(Data)

    print("Addition of all elements : ",Ans)

if __name__ == "__main__":
    main()