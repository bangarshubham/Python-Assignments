# Write a program which accept marks and display grade .
# Condition example : 
# >= 75 --> Distinction  , >= 60 --> First class
# >=50 --> Second class  , <50 --> Fail

def main():
    marks = float(input("Enter a marks : "))

    if(marks >= 75):
        print("Distinction")
    elif(marks >=60 and marks < 75):
        print("First class")
    elif(marks >=50 and marks < 60):
        print("Second class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()