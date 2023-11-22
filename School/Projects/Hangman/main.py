import random
from words import words

# Code for style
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

def strike(text):
    result = ''
    for c in text:
        result = result + c + '\u0336'
    return result

def italic(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D434 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D468 + ord(c) - ord('a'))
        else:
            result += c
    return result

def underline(text):
    result = ''
    for c in text:
        result = result + c + '\u0332'
    return result

def bubble_text(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D538 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D552 + ord(c) - ord('a'))
        elif '0' <= c <= '9':
            result += chr(0x1D7D8 + ord(c) - ord('0'))
        else:
            result += c
    return result

# List of words for the game
# words = ["man", "man123", "jerry kwon"]
correct_guesses = []
incorrect_guesses = []

# Function to display the game title
def display_title():
    print("\n\n" + bold("Welcome to Hangman").upper().center(62))
    print(f"""
          {italic('You can guess a single character,').center(40)}
                   {italic('a whole word,').center(25)}
                {italic('a bunch of characters,').center(30)}
                    {italic('and numbers').center(23)}
        {bubble_text('The answer can be anything we have multiple themes')}
                    {bubble_text(f'So Far We Only have {len(words)} words')}
          """.title())

# Function to pick a random word from the list
def choose_word():
    return random.choice(words)

def handle_guess(word, guess):
    # Split the guess into characters
    guesses = list(guess)
    
    for guess in guesses:
        if guess in correct_guesses or guess in incorrect_guesses:
            print("\n" + strike("Oops! You already guessed: " + guess))
        else:
            check_guess(word, guess)
    check_correct_guess(word)
    return True  # Return True if a new guess was made

def handle_num_guesses(word):
    numGuesses = num_of_Guesses(word)
    FnumGuesses = numGuesses
    while numGuesses > 0:
        print_word_as_underscores(word, correct_guesses)
        guess = input("\nPlease enter your guess: ").lower()
        
        # Check if the guess is a space or an empty string
        if guess.strip() == "":
            print("\n" + italic("You can't guess a space or an empty line. Please try again."))
            continue
        
        # Limit the guess to the number of remaining attempts
        guess = guess[:numGuesses]
        
        if handle_guess(word, guess):  # If a new guess was made, decrement numGuesses
            if guess not in word:  # Only decrease numGuesses if the guess was incorrect
                numGuesses -= len(guess)

        numGuesses = max(0, numGuesses)  # Ensure numGuesses never goes below zero

        print("\nYou have " + bold(str(numGuesses)) + " attempts left")
        
        if numGuesses <= 0:
            print("\n" + strike("Sorry, but you have exceeded " + str(numGuesses) + " attempts"))
            print("\nThe word was " + bold(word))
            break


def num_of_Guesses(word):
    numGuesses = len(word) + 5
    print("\nYou have " + bold(str(numGuesses)) + " guesses. Spend them wisely!")
    return numGuesses

# Function to check if all correct guesses form the word
def check_correct_guess(word):
    sorted_word = "".join(sorted(word.replace(' ', '')))
    sorted_guesses = "".join(sorted(correct_guesses))
    set_word = set(sorted_word)
    set_guesses = set(sorted_guesses)

    if set_word == set_guesses:
        print("\nCongratulations! You guessed it! The word was " + bold(word))
        quit()

# Function to check if a guess is correct or not
def check_guess(word, guess):
    print("\nYou guessed: " + guess)
    if guess in word:
        print("\nYay! You guessed correctly")
        correct_guesses.append(guess)
    else:
        print("\nSorry, you were incorrect")
        incorrect_guesses.append(guess)  # Add the incorrect guess to the list
    print("\nIncorrect guesses: \n" + strike(str(incorrect_guesses)))

def print_word_as_underscores(word, correct_guesses):
    output = ''
    for letter in word:
        if letter in correct_guesses or letter == ' ':
            output += letter + ' '
        else:
            output += '_ '
    print(output)

# Main function to run the game
def main():
    display_title()
    word = choose_word()
    # print(word)
    handle_num_guesses(word)

if __name__ == "__main__":
    main()