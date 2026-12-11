# Question : What is difference between : 
# a = 10
# b = 10
# and 
# a = [10]
# b = [10]
# Explain using id().

a= 10
b= 10

print("id of a:", id(a))    # output : id of a: 140711679905888
print("id of b:", id(b))    # output : id of b: 140711679905888 

a= [10]
b= [10]
print("id of a:", id(a))   # output : id of a: 1622441982720
print("id of b:", id(b))   # output : id of b: 1622443589888

# In the first case, both a and b are assigned the integer value 10. In Python, small integers are cached and reused, so both a and b point to the 
# same memory address, which is why their id() values are the same. it means interger are immutable and stored in the same memory location.

# In the second case, a and b are assigned separate list objects containing the value 10. Each list is a distinct object in memory, so their id() values are different, 
# indicating that they occupy different memory addresses. it means list are mutable and stored in different memory location.
