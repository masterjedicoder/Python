# 1. Basic print statement
print("Hello, World!")

# 2. Print with variable substitution
name = "Alice"
print(f"Hello, {name}!")

# 3. Print multiple variables
age = 25
print(f"Hello, {name}! You are {age} years old.")

# 4. Print with separator and end parameters
print("Hello", "World", sep=", ", end="!\n")

# 5. Print a list with unpacking
my_list = [1, 2, 3]
print(*my_list)

# 6. Print a dictionary with unpacking
my_dict = {"name": "Alice", "age": 25}
print(*my_dict)

# 7. Print a formatted number
num = 123.456789
print(f"{num:.2f}")

# 8. Print a table with alignment
table_data = [("Name", "Age"), ("Alice", 25), ("Bob", 30)]
for name, age in table_data:
    print(f"{name:<10} {age:>5}")

# 9. Print to a file (ensure the file is open in write mode)
# with open("output.txt", "w") as f:
#     print("Hello, file!", file=f)

# 10. Print with flush parameter (useful in buffering scenarios)
# print("Hello, flush!", flush=True)



# 11. Print a string multiple times
print("Hello " * 5)

# 12. Print a list as a comma-separated string
my_list = ['apple', 'banana', 'cherry']
print(', '.join(my_list))

# 13. Print a multi-line string
print("""
This is a
multi-line string
""")

# 14. Print with ASCII escape sequences
print("Hello,\nWorld!")  # newline
print("Hello,\tWorld!")  # tab

# 15. Print a string in reverse
print("Hello, World!"[::-1])

# 16. Print a string with a specific encoding
print("Hello, World!".encode("utf-8"))

# 17. Print a string with hexadecimal representation
print(":".join("{:02x}".format(ord(c)) for c in "Hello, World!"))

# 18. Print a string with binary representation
print(":".join(format(ord(c), 'b') for c in "Hello, World!"))

# 19. Print a string with octal representation
print(":".join(format(ord(c), 'o') for c in "Hello, World!"))

# 20. Print a string with a custom formatter
"""
class MyFormatter(string.Formatter):
    def format_field(self, value, format_spec):
        return value.upper()
formatter = MyFormatter()
print(formatter.format("Hello, {name}!", name="world"))
"""


# 21. Print a string with a specific width and alignment
# The following will print the string right-aligned within a field of width 20.
print(f'{"Hello, World!":>20}')

# 22. Print a string with zero padding
# The following will print the number 7 left-padded with zeros up to a field width of 5.
print(f'{7:05}')

# 23. Print a dictionary with pretty-printing
# The pprint module provides a capability to print Python data structures in a format which can be used as input to the interpreter.
import pprint
my_dict = {"name": "Alice", "age": 25, "hobbies": ["reading", "coding", "music"]}
pprint.pprint(my_dict)

# 24. Print a list with enumeration
# The enumerate function adds a counter to an iterable and returns it as an enumerate object.
my_list = ['apple', 'banana', 'cherry']
for i, item in enumerate(my_list):
    print(f'Item {i+1}: {item}')

# 25. Print a string with control characters removed
# The following will print the string with non-printable characters removed.
import string
s = "Hello,\nWorld!\t"
print("".join(filter(lambda x: x in string.printable, s)))

# 26. Print a string with a dynamic format string
# The following will print the number with a dynamic number of decimal places.
num = 123.456789
decimals = 3
print(f'{num:.{decimals}f}')

# 27. Print a string with a dynamic field width and alignment
# The following will print the string with a dynamic field width and alignment.
width = 20
alignment = '^'  # change to '<' for left-aligned, '>' for right-aligned
print(f'{s:{alignment}{width}}')

# 28. Print a string with a custom string representation
# The following will print the string with a custom string representation using the __str__ method.
class MyClass:
    def __str__(self):
        return "Hello, str!"
print(MyClass())

# 29. Print a string with escaped characters
# The following will print the string with escaped characters.
print("Hello,\\nWorld!")

# 30. Print a string with raw string representation
# The following will print the string with raw string representation.
print(r"Hello,\nWorld!")

# 31. Print a string with repr function
# The following will print the string with repr function.
print(repr("Hello,\nWorld!"))

# 32. Print a string with ascii function
# The following will print the string with ascii function.
print(ascii("Hello, World!"))

# 33. Print a string with str.format method
# The following will print the string with str.format method.
print("Hello, {}!".format("World"))

# 34. Print a string with % operator
# The following will print the string with % operator.
print("Hello, %s!" % "World")

# 35. Print a string with a custom print function
# The following will print the string with a custom print function.
def my_print(s):
    print(f"My print: {s}")
my_print("Hello, World!")

# 36. Print a string with a lambda function
# The following will print the string with a lambda function.
my_print = lambda s: print(f"My print: {s}")
my_print("Hello, World!")

# 37. Print a string with a generator expression
# The following will print the string with a generator expression.
print(''.join(str(i) for i in range(10)))

# 38. Print a string with a list comprehension
# The following will print the string with a list comprehension.
print(''.join([str(i) for i in range(10)]))

# 39. Print a string with a map function
# The following will print the string with a map function.
print(''.join(map(str, range(10))))


