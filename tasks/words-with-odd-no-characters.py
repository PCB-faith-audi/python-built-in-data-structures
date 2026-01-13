# Task 5: Words with odd number of characters
def task5():
    print("Task 5: Words with odd number of characters")

    # Store a list of words
    words = ["apple","banana","cherry","date","elderberry","fig","grape","honeydew"]

    # Use list comprehension to find words with odd number of characters
    odd_words = [word for word in words if len(word) % 2 != 0]

    print(f"Original list: {words}")
    print(f"Words with odd number of characters: {odd_words}")
    print("-" * 40)

task5()