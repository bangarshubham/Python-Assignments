# Write a lambda function using filter() which accept a list of numbers and returns the count of even numbers.

CountOfEven = lambda No : (No % 2 == 0) 

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    ResultData = list(filter(CountOfEven,Data))

    print("Count of even numbers : ",len(ResultData))

if __name__ == "__main__":
    main()
