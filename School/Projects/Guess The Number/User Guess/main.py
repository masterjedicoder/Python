import random

# Generate a random integer between 1 and 10000
sol_num = random.randint(1, 10000)
print(sol_num)

def get_user_guess():
    # This loop will continue until a valid guess is made or an exception is caught
    while True:
        try:
            # Ask the user for their guess
            num = int(input('Enter your guess: '))
            
            # Check if their guess is correct
            if num == sol_num:
                print(f"Yay! Good Job! You Guessed the Number! It Was {sol_num}")
                print()
                quit()
            
            # Check if their guess is greater than the correct number
            elif num > sol_num:
                print(f"{num} is too big")
                print()
            
            # Check if their guess is less than the correct number
            elif num < sol_num:
                print(f"{num} is too small")
                print()
            
            # If no error, break the loop
            break  
        except ValueError:
            # If the user enters a non-integer value, catch the ValueError exception
            print("Error: Please enter an integer.")
            print()

if __name__ == "__main__":
    # Give the player a total number of guesses they are allowed to take
    for times in range(10):
        print(f"You have {10-times} tries left")
        get_user_guess()
    
    # If the user runs out of guesses, print the correct answer
    print()
    print(f"The answer was: {sol_num}")
