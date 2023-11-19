import random


# Define a dictionary for the unique endings
endings = {
    'scissors': {'paper': 'cuts', 'lizard': 'decapitates'},
    'paper': {'rock': 'covers', 'spock': 'disproves'},
    'rock': {'lizard': 'crushes', 'scissors': 'crushes'},
    'lizard': {'spock': 'poisons', 'paper': 'eats'},
    'spock': {'scissors': 'smashes', 'rock': 'vaporizes'}
}

# List of possible states
states = ['rock', 'paper', 'scissors', 'lizard', 'spock']

# Variables to keep track of wins
comp_wins = 0
user_wins = 0

# Function for computer's choice
def comp_choice():
    # Computer picks a random choice from the states
    comp_picks = random.choice(states)
    return comp_picks

# Function for user's choice
def user_choice():
    # User inputs their choice
    user_picks = input('Please Choose your Move: ').lower()  # Convert the input to lowercase
    # Check if the user's choice is valid
    if user_picks in ['r', 'rock']:
        return 'rock'
    elif user_picks in ['p', 'paper']:
        return 'paper'
    elif user_picks in ['s', 'scissors']:
        return 'scissors'
    elif user_picks in ['l', 'lizard']:
        return 'lizard'
    elif user_picks in ['sp', 'spock']:
        return 'spock'
    elif user_picks == 'pony':  # Easter egg trigger
        print("""
              Congratulations! You've found the secret pony!
              Back in Young Sheldon, Sheldon and Missy came up with a game of
              Rock, Paper, Scissors, Candy, Pony to settle disagreements
              """)
        return user_choice() # Ask for the user's choice again
    else:
        return user_picks

# Function to setup the game
def setup():
    print("This is a game of rock paper scissors lizard spock".title().center(62))
    print(f"Your moves are {states}".center(62))
    print("Though You can put 'r', 'p', 's', 'l', 'sp'".center(62))
    print("""
          Scissors cuts paper and decapitates lizard
          Paper disproves Spock and covers Rock
          Rock crushes lizard and scissors
          Lizard eats Paper and poisons Spock
          Spock smashes Scissors and vaporizes Rock
          """)
    print("Enter 'Quit' or 'q' to end the game".center(62))
    print()

# Function for the gameplay
def game_play(comp_choice, user_choice):
    global comp_wins, user_wins
    # Check for tie
    if comp_choice == user_choice:
        print(f"Tie! You both chose {user_choice.title()}")
        print()
        
    # Check for computer win scenarios
    elif comp_choice in endings and user_choice in endings[comp_choice]:
        comp_wins += 1
        print(f"Computer Won! {comp_choice.title()} {endings[comp_choice][user_choice]} {user_choice.title()}!")
        print()

    # Check for user win scenarios
    elif user_choice in endings and comp_choice in endings[user_choice]:
        user_wins += 1
        print(f"User Won! {user_choice.title()} {endings[user_choice][comp_choice]} {comp_choice.title()}!")
        print()
        
    # Check for quit command
    elif user_choice in ['quit', 'q']:
        print()
        print(f"The Computer Won: {comp_wins} times")
        print(f"While You Won: {user_wins} times")
        if user_wins > comp_wins:
            print("Yay, you beat the Computer")
            print()
        elif user_wins == 0 and comp_wins >= user_wins:
            print("Wow... You didn't win even once... That's Just sad")
            print()
        elif user_wins < comp_wins:
            print("Ha, Imagine losing to a computer!")
            print()
        print("Thanks for playing")
        quit()
    
    # If none of the above conditions are met, print an error message
    else:
        print("Invalid input. Please enter either 'rock', 'paper', 'scissors', 'lizard', 'spock', or 'quit'.")
        print()

# Main function to run the game
def main():
    setup()
    while True:
        # Get the computer's and user's choices
        comp = comp_choice()
        user = user_choice()
        # Play the game with the chosen moves
        game_play(comp, user)


if __name__ == '__main__':
    main()
