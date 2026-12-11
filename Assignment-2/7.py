# Question : Why does the input() function always return string ? How can you convert it into another data type?

# Answer: The input() function in Python always returns a string because it is designed to read user input as text. 
# This allows for flexibility in handling different types of input, as the user can enter any characters, including letters, numbers, and symbols.
# To convert the input string into another data type, you can use type conversion functions such as int(), float(), or bool(). 
# For example, if you want to convert the input string to an integer, you can use int(input()). 
# Similarly, you can use float(input()) to convert it to a floating-point number or bool(input()) to convert it to a boolean value.


# Without type conversion
print("Enter first number: ")
No1 = input() # 21

print("Enter second number: ")
No2 = input() # 21


Ans = No1 + No2
print("Addition is : ",Ans) # output : Addition is :  1021

# With type conversion
print("Enter first number: ")
No1 = int(input()) # 21

print("Enter second number: ")
No2 = int(input()) # 21

Ans = No1 + No2
print("Addition is : ",Ans) # output : Addition is :  42