# Intitialization
num_guesses = 10
spaces = 100

# Ask the user for their favorite food
fav_food = input("What's your favorite food? ")

for i in range(1, spaces):
    print('')

# Initialize the counter
counter = 0

# Start guessing
while counter < num_guesses :
    # Ask the user to guess the favorite food
    guess = input("Guess my favorite food: ")

    # Check if the guess is correct
    if guess.lower() == fav_food.lower():
        print(f"Good Job Child. My favorite food was {fav_food}")
        break
    # Else adds the counter by one and try again
    else:
        counter += 1
        print("Sorry, that's not correct. Try Again")
        print(f"You have guessed {counter} times")

# If the user failes
if counter >= num_guesses:
    print("Too Many Tries")
    print(f"Sorry You failed. My favorite Food is {fav_food.title()}")
    
    
    
    
    
    
    
    
    
    