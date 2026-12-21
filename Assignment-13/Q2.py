# Write a program which accept radius of circle and prints area of circle.

def main():
    radius = float(input("Enter radius of circle : "))

    Pi = 3.14

    area = Pi * radius * radius

    print("Area of circle is : ",area) 

if __name__ == "__main__":
    main()