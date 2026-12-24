# Write a lambda function using filter() which accept list of strings and returns list of strings having length greater than 5.


ChkLength = lambda X : len(X) > 5

def main():
    Data = list()

    Size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(Size):
        x = input()
        Data.append(x)

    ResultData = list(filter(ChkLength , Data))

    print("List of strings having length greater than 5 is : ",ResultData)

if __name__ == "__main__":
    main()