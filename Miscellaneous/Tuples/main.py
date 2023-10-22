# Tupels are used with ()
# Lists use []
# The big difference between Lists and Tuples is immutablity
# Immutable = not changable
# Mutable = changable

alist = ["Program", "Python", 59]

print(alist)
alist[0] ="Code" # Changes Program to Code
print(alist)


atuple = ("Program", "Python", 59)
 
print(alist)
# If you try to do the same thing to tuples it dosnet work
"""
alist[0] ="Code"
print(alist)
"""
print("")
print("")
print("")
print("")

# Since Tuples are immutable they are faster than Lists
# The reason for that is because Lists are mutable(changable) they are stores on 2 blocks of memory
# But Tuples are immutable so they are stored in one block of memory
import timeit

# LIST SPEED TEST
print(timeit.timeit(stmt='["red", "blue", "green", 5, 34, 1, 23, 8, 4, "Hey"]', number=100000000))

# TUPLE SPEED TEST
print(timeit.timeit(stmt='("red", "blue", "green", 5, 34, 1, 23, 8, 4, "Hey")', number=100000000))


print("")
print("")
print("")
print("")

# Another difference between the two:
# In a list you want to store "Homogeneous Data"
# In a tuple you want to store "Hetrogenous Data"

# LIST

fruits = ["apple", "banana", "cherry"]

names = ["John", "Joe", "Jerry"]

ages = [12, 34, 236, 34, 2]

# TUPLE

name = ("Jerry Kwon", 12, "gamer")

print("")
print("")
print("")
print("")

# Unpacking a tuple
# You can also unpack a list but i just wanted to show how to do it

jerry = ("Jerry Kwon", 12, "gamer")

(name, age, hobby) = jerry
 
print(name)
print(age)
print(hobby)

print("")
print("")
print("")
print("")


# You don't need parentheses to write a tuple

noparrenthesistuple = 1,
print(type(noparrenthesistuple))

print("")
print("")
print("")
print("")


# Creating a tuple with one item
my_tuple = (28,) # note the comma
# Creating a list with one item
my_list = [28] # no comma needed


# You can have lists inside of tuples and vice versa
my_data = (0, "yo", [34, "hi", ("this", 4, ["is", "a", "list", ("inside", 0, "of a tuple", [3, 4, 7, 24, ("and", ["vice", ("versa", ["You", ("Having", 0, ["fun", "yet?"])])])])])])
print(my_data)
print(type(my_data))

# Tuples are also hashable, which means that you can use them as dictionary keys, which, by extension, means that you can do pattern matching with tuples
