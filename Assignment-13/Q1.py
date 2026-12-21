# Write a program which accept length and width of rectangle and print area.

def main():
    length = float(input("Enter a length : "))
    width = float(input("Enter a width : "))

    Area = length * width

    print("Area of rectangle is : ", Area)

if __name__ == "__main__":
    main()