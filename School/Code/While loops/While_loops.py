def space():
    for _ in range(2):
        print()

# Basic while loop
i = 0
while i < 5:
    print(f"Basic loop count: {i}")
    i += 1


space()
# While loop with else
i = 0
while i < 5:
    print(f"While loop with else count: {i}")
    i += 1
else:
    print("Loop has ended")


space()
# Infinite loop
# Uncomment the lines below to see it in action. Be careful, as this will run indefinitely.
# while True:
#     print("This is an infinite loop")
#space()


# Nested while loop
i = 0
while i < 3:
    j = 0
    while j < 3:
        print(f"Nested loop count: i={i}, j={j}")
        j += 1
    i += 1


space()
# While loop with break
i = 0
while i < 5:
    if i == 3:
        break
    print(f"While loop with break count: {i}")
    i += 1



space()
# While loop with continue
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(f"While loop with continue count: {i}")



"""
space()
# While loop with pass
i = 0
while i < 5:
    # This loop does nothing for each iteration
    pass
"""


space()
# While loop with a condition that is always true
condition = True
while condition:
    print("This loop will continue until 'condition' is False")
    condition = False



space()
# While loop with multiple conditions
i, j = 0, 5
while i < 5 and j > 0:
    print(f"While loop with multiple conditions count: i={i}, j={j}")
    i += 1
    j -= 1



space()
# While loop with a complex condition
i, j = 0, 5
while i < 5 or (j > 0 and j < 10):
    print(f"While loop with a complex condition count: i={i}, j={j}")
    i += 1
    j -= 1

# While loop with a function as a condition
def check_condition(i):
    return i < 5

i = 0
while check_condition(i):
    print(f"While loop with a function as a condition count: {i}")
    i += 1



space()
# While loop with a list
my_list = [1, 2, 3, 4, 5]
while my_list:
    print(f"While loop with a list count: {my_list.pop()}")



space()
# While loop with string manipulation
my_string = "Hello, World!"
while my_string:
    print(my_string)
    my_string = my_string[:-1]  # Remove the last character
    
space() 
# While loop with a dictionary
my_dict = {'a': 1, 'b': 2, 'c': 3}
while my_dict:
    key, value = my_dict.popitem()
    print(f"While loop with a dictionary count: key={key}, value={value}")



space()
# While loop with a set
my_set = {1, 2, 3, 4, 5}
while my_set:
    print(f"While loop with a set count: {my_set.pop()}")



space()
# While loop with a tuple
my_tuple = (1, 2, 3, 4, 5)
i = 0
while i < len(my_tuple):
    print(f"While loop with a tuple count: {my_tuple[i]}")
    i += 1




space()
# While loop with an iterator
my_list = [1, 2, 3, 4, 5]
my_iter = iter(my_list)
while True:
    try:
        print(f"While loop with an iterator count: {next(my_iter)}")
    except StopIteration:
        break



space()
# While loop with a generator
def my_generator():
    for i in range(5):
        yield i

my_gen = my_generator()
while True:
    try:
        print(f"While loop with a generator count: {next(my_gen)}")
    except StopIteration:
        break




space()
# While loop with a class
class MyClass:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1
        return self.count <= 5

my_class = MyClass()
while my_class.increment():
    print(f"While loop with a class count: {my_class.count}")