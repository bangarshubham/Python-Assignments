# Write a program to display - Data type , Memory address , size in bytes of a variable entered by user.
from sys import getsizeof

def Display():
    No = int(input("Enter a number : "))
    
    print("Data type is : ", type(No))

    print("Memory address : ", id(No))

    print("Size in bytes : ",getsizeof(No))

Display()
