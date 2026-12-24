# Write a lambda function using filter() which accept list of numbers and returns list of even numbers.

listOfEvenNo = lambda No : (No % 2 == 0)

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
       no = int(input())
       Data.append(no)

    ResultData = list(filter(listOfEvenNo,Data))

    print("List of even numbers : ",ResultData)

   
if __name__ == "__main__":
    main()