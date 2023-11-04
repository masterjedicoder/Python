# Constants ----------------------------------------------------------------
START = 1
END = 10
WIDTH = 3
# --------------------------------------------------------------------------

def print_row(n):
    """
    Prints a row of the multiplication table for a given number.
    
    Args:
    n (int): The number for which to print the multiplication table.
    """
    # Loops from START to END
    for i in range(START, END+1):
        # Multiply the current number by n and print it
        print(str(n * i).rjust(WIDTH), end=" ")
    # Move to the next line after printing all multiples of n
    print()

# Loops from START to END
for i in range(START, END+1):
    # Print a row of the multiplication table for the current number
    print_row(i)
