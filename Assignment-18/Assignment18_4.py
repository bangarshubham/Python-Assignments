# Write a program which accept N numbers from user and store it into list. Accept one another number from user 
# and return frequency of that number from list.

# Input :  Number of elements : 11
# Input Elements : 13   5   45  7   4   56  5   34  2   5   65
# Element to search : 5
# Output : 3

def CountFrequency(Values,No):
    Count = 0 

    for no in Values:
        if(no == No):
            Count = Count + 1

    return Count


def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    No = int(input("Enter element to search : "))

    Ans = CountFrequency(Data,No)

    print("Frequency of given number in the list is : ",Ans)

if __name__ == "__main__":
    main()