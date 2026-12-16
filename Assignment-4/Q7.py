# Predict the output:

d = {1: "One", 1: "ONE", 2: "Two"}

print(d)

# Explain : In Python, dictionary keys must be unique. If you define a dictionary with duplicate keys, 
# the last value assigned to that key will overwrite any previous values. 
# In this case, the key 1 is defined twice, so the value "ONE" will overwrite the value "One". 
# Therefore, the output will be:
#{1: 'ONE', 2: 'Two'}
