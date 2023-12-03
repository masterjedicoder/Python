# Define the range for the guessing game
# Range is in a tuple, immutable
ranges = 1, 100

# Function to perform binary search
def binary_search(mid, high, low):
    attempts = 0  # Initialize the number of attempts
    while low <= high:  # Continue while the range is valid
        try: # Tries this block of code
            user_input = get_user_input()  # Get user input
            if user_input in ['c', 'correct']:  # If the guess is correct
                get_equal(attempts, mid)  # Prints the win message from the Equal Function
                break  # End the game
            elif user_input in ['l', 'low']:  # If the guess is too low
                low = get_lower(mid)  # Increase the lower bound
                mid = find_mid(high, low)  # Calculate a new midpoint
                print(f"\nI guess your number is {mid}\n")  # Print the new guess
                attempts += 1  # Increase the number of attempts
            elif user_input in ['h', 'high']:  # If the guess is too high
                high = get_higher(mid)  # Decrease the upper bound
                mid = find_mid(high, low)  # Calculate a new midpoint
                print(f"\nI guess your number is {mid}\n")  # Prints the new guess
                attempts += 1  # Increase the number of attempts
        except Exception as e: # If something goes wrong prints the error message
            # If the user input is not recognized
            print("\nSorry There Was An Error. Please try again\n")  # Prints an error message

# Function to print the first guess to start off the game
def first_guess(mid):
    print(f"\nMy First Guess is {mid}\n")  # Prints first guess
    return mid  # Return first guess

# Function to calculate the midpoint of a range
def find_mid(high, low):
    mid = (low + high) // 2  # Calculate the midpoint by adding the lowest and highest values together to get the range and dividing by two
    return mid  # Return the midpoint

# Function to get user feedback
def get_user_input():
    print("Type 'C' for correct, 'L' for too low, 'H' for too high")  # Print the instructions
    inp = str(input("Is The Answer Correct, Too Low, or Too High? ")).lower()  # Gets the user input
    if inp not in ['c', 'correct', 'l', 'low', 'h', 'high']:
        raise ValueError(f"\nUnexpected input: {inp}\n")
    return inp  # Return user input

# Function to increase the lower bound
def get_lower(mid):
    return mid + 1  # Return the increased lower bound

# Function to decrease the upper bound
def get_higher(mid):
    return mid - 1  # Return the decreased upper bound

# Function to print the win message
def get_equal(attempts, mid):
    print(f"\nYay Thanks For Playing!")  # Prints win message
    print(f"I Got The Answer: '{mid}' in {attempts} tries!\n")  # Print the number of attempts and the correct guess

# Function to run the game
def run():
    low, high = ranges[0], ranges[1]  # Gets the lower AND upper bound from the range

    mid = find_mid(high, low)  # Calculate the initial midpoint and sets to the var 'mid'
    mid = first_guess(mid)  # Print the first guess and updates the var 'mid'
    binary_search(mid, high, low)  # Start the binary search with the specified parameters

# Runs The Game if its Run Directly
if __name__ == "__main__":
    run()