# Predict the output:

s = "Python"
print(id(s))

s = s + "3"
print(id(s))

# Explanation: In Python, strings are immutable. When you concatenate "3" to the string "Python", 
# a new string object is created, and the id of the new string will be different from the original string's id.