# Task 1: List of Integers and Sum
def task1():
    print("Task 1: List of Integers and Sum")
    print("Enter integers separated by spaces:")

    #Accept user input and convert to list of integers
    user_input = input("Enter numbers: ")
    numbers = [int(num) for num in user_input.split()]

    # Compute sum
    total_sum = sum(numbers)

    print(f"The list of integers is: {numbers}")
    print(f"The sum of the integers is: {total_sum}")
    print("-" * 40)

task1()