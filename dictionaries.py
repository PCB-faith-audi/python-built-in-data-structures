# CREATE A DICTIONARY IN PYTHON
capital_city = {
    "USA": "Washington, D.C.",
    "France": "Paris",
    "Japan": "Tokyo"
}
print(capital_city)
# Output: {'USA': 'Washington, D.C.', 'France': 'Paris', 'Japan': 'Tokyo'}

# dictionary with keys and values of different data types
numbers = {
    1: "One",
    2: "Two",
    3: "Three"
}
print(numbers)
# Output: {1: 'One', 2: 'Two', 3: 'Three'}


# Add elements to a python dictionary
capital_city = {"Germany": "Berlin", "Italy": "Rome"}
print("Initial Dictionary:", capital_city)
capital_city["Canada"] = "Ottawa"
print("Updated Dictionary:", capital_city)
# Output:
# Initial Dictionary: {'USA': 'Washington, D.C.', 'France': 'Paris', 'Japan': 'Tokyo', 'Germany': 'Berlin', 'Italy': 'Rome'}
# Updated Dictionary: {'USA': 'Washington, D.C.', 'France': 'Paris', 'Japan': 'Tokyo', 'Germany': 'Berlin', 'Italy': 'Rome', 'Canada': 'Ottawa'}


# Change value of dictionary
student_id = {111: "Alice", 112: "Bob", 113: "Charlie"}
print("Before Update:", student_id)
del student_id[112]
print("After Deletion:", student_id)
# Output:
# Before Update: {111: 'Alice', 112: 'Bob', 113: 'Charlie'}
# After Deletion: {111: 'Alice', 113: 'Charlie'}    


# Accessing dictionary elements
student_id = {111: "Alice", 112: "Bob", 113: "Charlie"}
print(student_id[111])  # Output: Alice
print(student_id[112])  # Output: Bob
student_id = {111: "Alice", 112: "Bob", 113: "Charlie"}
try:
    print(student_id[211])
except KeyError as e:
    print(f"KeyError: {e}")


#Removing elements from a dictionary
student_id = {111: "Alice", 112: "Bob", 113: "Charlie"}
print("Initial Dictionary:", student_id)
del student_id[112]
print("Updated Dictionary:", student_id)
# Output:
# Initial Dictionary: {111: 'Alice', 112: 'Bob', 113: 'Charlie'}
# Updated Dictionary: {111: 'Alice', 113: 'Charlie'}

student_id = {111: "Alice", 112: "Bob", 113: "Charlie"}
#delete student_id dictionary
del student_id
try:
    print(student_id)
except NameError as e:
    print(f"NameError: {e}")

# Dictionary Membership Test
squares = {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# Output: True
print(1 in squares)
# Output: True
print(2 in squares)
# Output: True
# membership tests for key only not value
print(25 in squares)
# Output: False


# Iterating through a dictionary
squares = {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
for i in squares:
    print(squares[i])
# Output:
# 1
# 4
# 9
# 16
# 25