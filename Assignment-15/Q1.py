# Write a lambda function using map() which accept a list of numbers and returns list of squares of each number

listOfSquares = lambda No : No * No

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
       no = int(input())
       Data.append(no)

    ResultData = list(map(listOfSquares,Data))

    print("List of squares of each number : ",ResultData)

   
if __name__ == "__main__":
    main()