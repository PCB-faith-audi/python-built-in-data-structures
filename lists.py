# A list of the three numbers
numbers = [10, 20, 30]
print(numbers)

# empty list 
my_list = []
print(my_list)

# list with mixed data types
my_list = [1, "Hello", 3.4] # int, str, float
print(my_list)

# Access python list elements
languages = ["Python", "Java", "C++", "JavaScript", "C#"]
# access item at index 0
print(languages[0])  # Output: Python
# access item at index 2
print(languages[2])  # Output: C++


languages = ["Python", "Java", "C++", "JavaScript", "C#"]
# access item at index 0
# List slicing in Python
print(languages[0:3])  # Output: ['Python', 'Java', 'C++']
my_list = ['p', 'r', 'o', 'g', 'r', 'a', 'm']
# elements from index 2 to 4
print(my_list[2:5])  # Output: ['o', 'g', 'r']
# elements from index 4 to end
print(my_list[4:])   # Output: ['r', 'a', 'm']
# elements from start to index 3
print(my_list[:3])   # Output: ['p', 'r', 'o']
# items beginning to end
print(my_list[:])    # Output: ['p', 'r', 'o', 'g', 'r', 'a', 'm']
# negative indexing
print(my_list[-4:-1])  # Output: ['g', 'r', 'a']


numbers = [10, 20, 30, 40, 50]
print("Before Append:", numbers)
# using append method
numbers.append(35)
print("After Append:", numbers)

#Output
# Before Append: [10, 20, 30, 40, 50]
# After Append: [10, 20, 30, 40, 50, 35]


prime_numbers = [2, 3, 5, 7]
print("List1:", prime_numbers)

even_numbers = [2, 4, 6, 8]
print("List2:", even_numbers)

# join two lists
prime_numbers.extend(even_numbers)
print("List after append:", prime_numbers)
# Output:
# List1: [2, 3, 5, 7]
# List2: [2, 4, 6, 8]
# Extended List: [2, 3, 5, 7, 2, 4, 6, 8]


languages = ["Python", "Java", "C++"]
# changing the third item to 'C'
languages[2] = "C"
print(languages)
# Output: ['Python', 'Java', 'C']

# REMOVING ELEMENTS FROM A LIST

#using del()
languages = ["Python", "Java", "C++", "JavaScript"]
# deleting the second item
del languages[1]
print(languages)
# Output: ['Python', 'C++', 'JavaScript']
# deleting the last item
del languages[-1]
print(languages)
# Output: ['Python', 'C++']
# delete first two items
del languages[0:2]
print(languages)
# Output: []

# using remove()
languages = ["Python", "Java", "C++", "JavaScript", "C#", "Ruby", "Go"]
# removing 'JavaScript'
languages.remove("JavaScript")
print(languages)
# Output: ['Python', 'Java', 'C++', 'C#', 'Ruby', 'Go']


# iterating through a list
fruits = ["Apple", "Banana", "Cherry"]
for fruit in fruits:
    print(fruit)


# Python List Comprehension
numbers = [number*number for number in range(1, 6)]
print(numbers)
# Output: [1, 4, 9, 16, 25]