# Intitialization
def bold(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D400 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D434 + ord(c) - ord('a'))
        else:
            result += c
    return result

num_guesses = 10
spaces = 100

#Title
def title(text):
    print(bold(text).title().center(58, '-'))
title('Try to guess your Freinds favorite food')

# Ask the user for their favorite food
fav_food = input("What's your favorite food? ")

for i in range(1, spaces):
    print(''.center(62,'-'))

# Initialize the counter
counter = 0

# Prints Title in Bold
title('Try to guess your Freinds favorite food')
title('--------------------------------------------------------------')
title('Please dont scroll up as')
title('this is an Online Editor and has limits')

print()
# Start guessing
while counter < num_guesses :
    # Ask the user to guess the favorite food
    print("Guess my favorite food:".rjust(30), end='')
    guess = input(" ")

    # Check if the guess is correct
    if guess.lower() == fav_food.lower():
        print(f"Good Job Child. My favorite food was {fav_food}")
        break
    # Else adds the counter by one and try again
    else:
        counter += 1
        print(f"Sorry, {guess.title()} is not correct. Try Again")
        print(bold(f"You have guessed {counter} times"))

# If the user failes
if counter >= num_guesses:
    print("Too Many Tries")
    print(f"Sorry You failed. My favorite Food is {fav_food.title()}")
    
    
   
