# Question : What is the purpose of getsizeof() ? Why is memory size different for different data types ?

# Answer: The getsizeof() function in Python is used to determine the memory size (in bytes) of an object. It returns the size of the object in memory, including the overhead associated with the object itself.
# The memory size can vary for different data types because different types of objects have different internal structures and storage requirements. 
# For example, an integer may require less memory than a list or a string, as lists and strings can contain multiple elements and have additional overhead for managing their contents. 
# Additionally, the size of an object can also depend on the specific implementation of Python being used (e.g., CPython, PyPy) and the version of Python, as optimizations and changes in memory management can affect the size of objects.

from sys import getsizeof

a= 10
b= 10.5
c= "Hello"
d= [1, 2, 3]

print("Size of a:", getsizeof(a))  # output : Size of a: 28

print("Size of b:", getsizeof(b))  # output : Size of b: 24

print("Size of c:", getsizeof(c))  # output : Size of c: 55

print("Size of d:", getsizeof(d))  # output : Size of d: 64