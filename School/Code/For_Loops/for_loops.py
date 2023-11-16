def spprint():
    for _ in range(2):
        print()


# Iterating through a list
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print(fruit)


spprint()
# Iterating through a string
for char in 'Hello, World!':
    print(char)


spprint()
# Iterating through a dictionary
student_grades = {'John': 'A', 'Emily': 'B+', 'George': 'C'}
for student in student_grades:
    print(student, student_grades[student])


spprint()
# Using the range() function
for i in range(5):
    print(i)



spprint()
# Nested loops
for i in range(3):
    for j in range(3):
        print(i, j)



spprint()
# List comprehensions
squares = [i**2 for i in range(10)]
print(squares)



spprint()
# Enumerate function for getting index
for i, fruit in enumerate(fruits):
    print(f"I have {fruit} at position {i}")



spprint()
# Using _ in a for loop
# The _ character is often used in loops as a throwaway variable to indicate that the loop variable isn't actually used.
for _ in range(5):
    print('Hello, World!')



spprint()
# Using a for loop with tuple unpacking
pairs = [(1, 'one'), (2, 'two'), (3, 'three')]
for number, name in pairs:
    print(f"The number {number} is called {name}.")



spprint()
# Using a for loop with a list of dictionaries
list_of_dicts = [{'name': 'John', 'age': 25}, {'name': 'Jane', 'age': 30}]
for dict in list_of_dicts:
    print(f"{dict['name']} is {dict['age']} years old.")

spprint()
# Using a for loop with the zip() function
# The zip() function can be used to iterate over two or more lists in parallel.
names = ['John', 'Jane', 'George']
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old.")


spprint()
# Using a for loop with the reversed() function
# The reversed() function can be used to iterate over a sequence in reverse order.
for i in reversed(range(5)):
    print(i)


spprint()
# Using a for loop with the sorted() function
# The sorted() function can be used to iterate over a sequence in sorted order.
numbers = [6, 1, 5, 2, 4, 3]
for number in sorted(numbers):
    print(number)



spprint()
# Using a for loop with the set() function
# The set() function can be used to remove duplicate elements from a sequence.
duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
for number in set(duplicates):
    print(number)




spprint()
# Using a for loop with the break statement
# The break statement can be used to exit the loop prematurely.
for i in range(5):
    if i == 3:
        break
    print(i)




spprint()
# Using a for loop with the continue statement
# The continue statement can be used to skip the current iteration and move on to the next one.
for i in range(5):
    if i == 3:
        continue
    print(i)




spprint()
# Using a for loop with the else clause
# The else clause is executed after the loop has finished, but only if the loop completed normally (i.e., it did not exit due to a break statement).
for i in range(5):
    print(i)
else:
    print("Loop finished.")

spprint()
# Iterating over a sequence while keeping track of the index using enumerate
names = ['Alice', 'Bob', 'Charlie']
for i, name in enumerate(names):
    print(f"Name {i} is {name}")



spprint()
# Using a for loop to flatten a nested list
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [num for sublist in nested_list for num in sublist]
print(flattened_list)




spprint()
# Using a for loop with itertools.product to generate all possible combinations
import itertools
for combination in itertools.product([0, 1], repeat=3):
    print(combination)




spprint()
# Using a for loop with itertools.permutations to generate all possible permutations
for permutation in itertools.permutations('ABC'):
    print(permutation)




spprint()
# Using a for loop with a generator
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b



spprint()
# Print the first 10 numbers in the Fibonacci sequence
for index, fibonacci_number in zip(range(10), fibonacci()):
    print(f"Fibonacci number {index} is {fibonacci_number}")



spprint()
# Using a for loop with a generator expression
# This is similar to a list comprehension, but it creates a generator object without storing the entire list in memory
gen = (x**2 for x in range(10))
for num in gen:
    print(num)


spprint()
