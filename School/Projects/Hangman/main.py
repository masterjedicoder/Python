import random

words = ["cat", "dog", "tree", "house", "bicycle", "elephant", "giraffe", "dictionary", "university", "multimedia"]
wrong_guesses = []
correct_guesses = []

def pick_word():
    word = random.choice(words)
    return word

def setup_lines(num):
    return ['_'] * num

def print_lines(lines):
    print('\nCurrent Word Status:')
    print(' '.join(lines))
    print()

def user_guess(word, lines, attempts):
    guess = input("\nGuess a Character: ").lower()
    for char in guess:
        if char in correct_guesses or char in wrong_guesses:
            print(f"You've already guessed '{char}'.")
        elif char in word:
            print(f"Good job! '{char}' is in the word.")
            correct_guesses.append(char)
            for i, char_in_word in enumerate(word):
                if char_in_word == char:
                    lines[i] = char
        else:
            print(f"Sorry, '{char}' is not in the word.")
            wrong_guesses.append(char)
            attempts += 1
        print("Wrong Guesses: ", ', '.join(wrong_guesses))
        print_lines(lines)
        print(f"You have {10 - attempts} guesses left.")
    return attempts

def main():
    word = pick_word()
    lines = setup_lines(len(word))
    print_lines(lines)
    attempts = 0
    while '_' in lines and attempts < 10:
        attempts = user_guess(word, lines, attempts)
    if '_' in lines:
        print(f"\nYou've crossed the line of too many attempts. The correct word was: {word}")
    else:
        print(f"\nCongratulations! You've guessed the word: {word}")

if __name__ == "__main__":
    main()
