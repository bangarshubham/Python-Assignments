# Write a lambda function using filter() which accept a list of numbers and returns list of numbers divisible by both 3 and 5.


ChkDivisible = lambda No : (No % 3 == 0) and (No % 5 == 0)

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    ResultData = list(filter(ChkDivisible,Data))

    print("List of numbers divisible by both 3 and 5 is : ",ResultData)

if __name__ == "__main__":
    main()

