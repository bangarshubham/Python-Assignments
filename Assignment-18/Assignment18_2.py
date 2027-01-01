# Write a program which accept N numbers from user and store it into list . Return maximum number from that list.
# Input : Number of elements : 7
# Input Elements : 13, 5, 45, 7, 4, 56, 34
# Output : 56

def findMax(Values):
    max = Values[0]

    for no in Values:
        if(no > max):
            max = no

    return max

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = findMax(Data)

    print("Max number in the given list is : ",Ans)

if __name__ == "__main__":
    main()

