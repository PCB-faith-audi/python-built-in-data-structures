# create a set of integer type
student_id = {111, 112, 113, 114}
print('Student ID:', student_id)
# create a set of string type
vowel_letters = {'a', 'e', 'i', 'o', 'u'}
print('Vowel Letters:', vowel_letters)
# create a set of mixed data types
mixed_set = {1, 'Hello', 3.14, True}
print('Set of mixed Set:', mixed_set)
# output
# Student ID: {112, 113, 114, 111}
# Vowel Letters: {'a', 'e', 'i', 'o', 'u'}
# Set of mixed Set: {1, 3.14, 'Hello', True}


# create an empty set
empty_set = set()
# create an empty dictionary
empty_dict = {}
# check data type of empty_set
print('Data type of empty_set:', type(empty_set))
# check data type of empty_dict
print('Data type of empty_dict:', type(empty_dict))
# output
# Data type of empty_set: <class 'set'>
# Data type of empty_dict: <class 'dict'>


# duplicate item in a set
numbers = {1, 2, 2, 3, 4, 4, 5}
print(numbers) # Output: {1, 2, 3, 4, 5}


# adding elements to a set
fruits = {'apple', 'banana', 'cherry'}
print('Before adding:', fruits)
fruits.add('orange')
print('After adding:', fruits)
# Output:
# Before adding: {'banana', 'cherry', 'apple'}
# After adding: {'banana', 'cherry', 'orange', 'apple'}



companies = {'Lacoste', 'Nike', 'Adidas'}
tech_companies = ['Google', 'Apple', 'Microsoft']
companies.update(tech_companies)
print(companies)
# Output: {'Lacoste', 'Nike', 'Adidas', 'Google', 'Apple', 'Microsoft'}


# removing elements from a set
colors = {'red', 'green', 'blue', 'yellow'}
print('Before removing:', colors)
# remove 'green' from the set
removed_color = colors.discard('green')
print('set after remove():', colors)
# Output:
# Before removing: {'red', 'green', 'blue', 'yellow'}
# set after remove(): {'red', 'blue', 'yellow'}


fruits = {'apple', 'banana', 'cherry'}
# for loop to access each fruits
for fruit in fruits:
    print(fruit)
# Output:
# apple
# banana    


even_numbers = {2, 4, 6, 8, 10}
print('set:', even_numbers)
# find number of elements
print('Total Elements:', len(even_numbers))
# Output:
# set: {2, 4, 6, 8, 10}
# Total Elements: 5


# first set
A = {1, 3, 5}
# second set
B = {0, 2, 4}
# perform union operation using |
print('Union using | :', A | B)
# perform union operation using union() method
print('Union using union():', A.union(B))
# Output:
# Union using | : {0, 1, 2, 3, 4, 5}
# Union using union(): {0, 1, 2, 3, 4, 5}


# first set
A = {1, 3, 5}
# second set
B = {1, 2, 3}
# perform intersection operation using &
print('Intersection using & :', A & B)
# perform intersection operation using intersection() method
print('Intersection using intersection():', A.intersection(B))
# Output:
# Intersection using & : {1, 3}     
# Intersection using intersection(): {1, 3}


# first set
A = {2, 3, 5}
# second set
B = {1, 2, 6}
# perform difference operation using -
print('Difference using - :', A - B)
# perform difference operation using difference() method
print('Difference using difference():', A.difference(B))
# Output:
# Difference using - : {3, 5}
# Difference using difference(): {3, 5}


# first set
A = {2, 3, 5}
# second set
B = {1, 2, 6}
# perform symmetric difference operation using &
print('using^ :', A ^ B)
# perform symmetric difference operation using symmetric_difference() method
print('using symmetric_difference():', A.symmetric_difference(B))
# Output:
# using^ : {1, 3, 5, 6}
# using symmetric_difference(): {1, 3, 5, 6}


# first set
A = {1, 3, 5}
# second set
B = {3, 5, 1}
# perform difference operation using &
if A == B:
    print('Set A and Set B are equal')
else:
    print('Set A and Set B are not equal')
# Output:
# Set A and Set B are equal