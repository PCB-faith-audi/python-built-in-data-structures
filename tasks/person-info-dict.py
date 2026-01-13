# Task 3: Person information Dictionary
def task3():
    print("\nTask 3: Person Information")

    # Initialize empty dictionary
    person_info = {}

    # Ask user for input and store in dictionary
    person_info['name'] = input("Enter your name: ")
    person_info['age'] = input("Enter your age: ")
    person_info['favorite_color'] = input("Enter your favorite color: ")

    # Print the dictionary
    print("\nPerson Information:")
    print(person_info)
    print("-" * 40)

task3()