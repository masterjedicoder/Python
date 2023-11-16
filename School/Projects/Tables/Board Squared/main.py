# Constants
START = 0
END = 8
WIDTH = 3

def print_row(n):
    """
    Prints a row of the square of the sum of the coordinates for a given number.
    
    Args:
    n (int): The number for which to print the square of the sum of the coordinates.
    """
    # Loops from START to END
    for i in range(START, END+1):
        # Adds the current number by n, squares it and print it
        print(str((n + i)**2).rjust(WIDTH), end=" ")
    
    # Move to the next line after printing all squares of sums of n
    print()

# Loops from START to END
for i in range(START, END+1):
    # Print a row of the square of the sum of the coordinates for the current number
    print_row(i)
