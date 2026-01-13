# Task 4: Sets of integers and their intersection
def task4():
    print("\nTask 4: Sets and Common Elements")

    # First set
    print("Enter integers for the first set (separated by spaces):")
    set1input = input("First set:")
    set1 = set(int(num) for num in set1input.split())

    # Second set
    print("Enter integers for the second set (separated by spaces):")
    set2input = input("Second set:")
    set2 = set(int(num) for num in set2input.split())

    # Find common elements
    common_elements = set1.intersection(set2)
    print(f"\nSet 1: {set1}")
    print(f"Set 2: {set2}")
    print(f"Common elements: {common_elements}")
    print("-" * 40)

task4()