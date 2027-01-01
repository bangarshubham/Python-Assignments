# Write a program which accept N numbers from user and store it into list . Return minimum number from that list.
# Input : Number of elements : 4
# Input Elements : 13, 5, 45, 7
# Output : 7

def findMin(Values):
    min = Values[0]
    
    for no in Values:
        if(no < min):
            min = no

    return min

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = findMin(Data)

    print("Minimum number in the given list is : ",Ans)

if __name__ == "__main__":
    main()
