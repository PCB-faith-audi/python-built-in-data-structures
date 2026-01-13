# create string type variables
name = "Python"
print(name)
greeting = 'Hello, World!'
print(greeting)


greet = 'hello'
# access 1st index element
print(greet[1])  # Output: e

# access 4th index element
print(greet[-4])  # Output: e

# access character from 1st indes to 3rd index
print(greet[1:4])  # Output: "ell"


message = "Hello, World!"
try:
	message[0] = 'h'  # This will raise an error (strings are immutable)
except TypeError as e:
	print(f"TypeError: {e}")

# Alternative: create a new string instead of mutating in place
message = 'h' + message[1:]
print(message)
# assign new string to message variable
message = "hello, World!"
message = "Hello, Friends!"
print(message)  # Output: hello, Friends!


# multiline string
message = """
Never gonna give you up
Never gonna let you down
"""
print(message)
# Output:
# Never gonna give you up
# Never gonna let you down


str1 = "Hello, World!"
str2 = "Python Programming"
str3 = "Data Science"
# compare str1 and str2
print(str1 == str2)  # Output: False
# compare str2 and str3
print(str2 == str3)  # Output: True


greet = "Hello,"
name = " Alice"
# concatenate greet and name
result = greet + name
print(result)  # Output: Hello, Alice


greet = 'Hello'
# iterating through greet string
for letter in greet:
    print(letter)
# Output:
# H
# e
# l     
# l
# o


greet = "Hello, World!"
# count length of greet string
print(len(greet))  # Output: 13


# string membership test
print('H' in 'Hello')  # Output: True
print('h' in 'Hello')  # Output: False


# escape sequences in pyhton
#example = "He said, "what's there?""
#print(example)  # This will raise a syntax error
example = 'He said, "what\'s there?"'
print(example)  # Output: He said, "what's there?"


name = 'Cathy'
country = "USA"
print(f'{name} lives in {country}.')  # Output: Cathy lives in USA.
