# Question : Predict the output :
# a = 10
# b = 10
# print(id(a) == id(b))
# Explain why this happens.

# Answer: The output of the code will be True.
# This happens because in Python, small integers (typically between -5 and 256) are cached and reused for performance reasons. 
# When you assign the value 10 to both variables a and b, they both reference the same memory location where the integer 10 is stored. 
# Therefore the id() function returns the same memory address for both variables resulting in the comparison id(a) == id(b) evaluating to True.

a= 10
b= 10
print(id(a) == id(b))  # output : True