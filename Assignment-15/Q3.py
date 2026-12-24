# Write a lambda function using filter() which accept list of numbers and returns list of odd numbers.

listOfOddNo = lambda No : (No % 2 != 0)

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
       no = int(input())
       Data.append(no)

    ResultData = list(filter(listOfOddNo,Data))

    print("List of odd numbers : ",ResultData)

   
if __name__ == "__main__":
    main()