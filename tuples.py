# CREATE A PYTHON TUPLE WITH ONE ELEMENT
var1 = ("hello")
print(type(var1))
# Output: <class 'str'>

# creating a tuple having one element
var2 = ("hello",)
print(type(var2))
# Output: <class 'tuple'>

# parantheses is optional
var3 = "hello",
print(type(var3))
# Output: <class 'tuple'>


# Indexing
# accessing tuple elements using indexing
letters = ('p', 'y', 't', 'h', 'o', 'n')
print(letters[0])  # Output: 'p'
print(letters[3])  # Output: 'h'

# Negative Indexing
# accessing tuple elements using negative indexing
print(letters[-1])  # Output: 'n'
print(letters[-4])  # Output: 'h'


# PYTHON TUPLE METHODS
my_tuple = (1, 2, 3, 2, 4, 2, 5)
print(my_tuple.count(2))  # Output: 3
print(my_tuple.index(4))  # Output: 4