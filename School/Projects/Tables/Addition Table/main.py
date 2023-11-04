
# Constants ----------------------------------------------------------------
START = 1
END = 10
WIDTH = 3
# --------------------------------------------------------------------------

def print_row(n):
    """
    Prints a row of the addition table for a given number.
    
    Args:
    n (int): The number for which to print the addition table.
    """
    # Print the row number first
    print(str(n).rjust(WIDTH), end=" ")
    
    # Loops from START to END
    for i in range(START, END+1):
        # Adds the current number by n and print it
        print(str(n + i).rjust(WIDTH), end=" ")
    
    # Move to the next line after printing all sums of n
    print()

# Print the first row of the table (column headers)
print('+'.rjust(WIDTH) + ' ' + ' '.join([str(i).rjust(WIDTH) for i in range(START, END+1)]))

# Loops from START to END
for i in range(START, END+1):
    # Print a row of the addition table for the current number
    print_row(i)