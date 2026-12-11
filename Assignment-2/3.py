# Question : What does the id function return ? Is the value returned by id() same for two variables holding same value ?

# Answer: The id() function in Python returns the unique identifier (memory address) of an object. It is used to determine the identity of an object in memory.
# The value returned by id() is not necessarily the same for two variables holding the same value, as it depends on whether the objects are mutable or immutable and how Python handles their storage in memory.