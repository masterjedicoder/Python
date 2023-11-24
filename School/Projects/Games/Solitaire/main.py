import random, pydeck
from functools import partial

# Function to draw a card from the deck
def Draw_Card(draw_pile, deck):
    try:
        if deck:  # Check if there are cards left in the deck
            draw_pile.append(draw_card(deck))
            print("Drawing Card...")
        else:
            print("The deck is empty.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to move a card from the draw pile to the foundation
def Move_Card_from_Draw_to_Foundation():
    try:
        print("Moving Card from Draw to Foundation...")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to move a card from the draw pile to the tableaux
def Move_Card_from_Draw_to_Tableux():
    try:
        print("Moving Card from Draw to Tableux...")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to move a card from the tableaux to another tableaux
def Move_Card_from_Tableaux_to_Tableaux():
    try:
        print("Moving Card from Tableux to Tableux...")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to move a card from the tableaux to the foundation
def Move_Card_from_Tableaux_to_Foundation():
    try:
        print("Moving Card from Tableux to Foundation...")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to move a card from the foundation to the tableaux
def Move_Card_from_Foundation_to_Tableux():
    try:
        print("Moving Card from Foundation to Tableux...")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to end the game
def End_Game():
    try:
        print("Ending Game...")
        print()
        quit()
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to get user input and call the corresponding function
def get_input(user_input, draw_pile, deck):
    inputs = {
        'd': partial(Draw_Card, draw_pile, deck), # Draw Card
        'f': Move_Card_from_Draw_to_Foundation, # Move Card from Draw to Foundation
        'p': Move_Card_from_Draw_to_Tableux, # Move Card from Draw to Tableux
        't': Move_Card_from_Tableaux_to_Tableaux, # Move Card from Tableaux to Tableaux
        'm': Move_Card_from_Tableaux_to_Foundation, # Move Card from Tableaux to Foundation
        'x': Move_Card_from_Foundation_to_Tableux, # Move Card from Foundation to Tableux
        'e': End_Game # End Game
    }
    # Call the function corresponding to the user's input
    try:
        if user_input in inputs:
            print()
            inputs[user_input]()
            print()
        else:
            print("Invalid input. Please try again.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to shuffle the deck
def get_shuffle_deck():
    try:
        shuffled_deck = pydeck.shuffle(pydeck.deck)
        return shuffled_deck
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to draw a card from the deck
def draw_card(deck):
    try:
        return deck.pop(0)
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to place the deck
def place_deck(deck):
    try:
        t = [[draw_card(deck) for _ in range(i)] for i in range(1, 8)]
        foundation = ['F0', 'F1', 'F2', 'F3']
        print("----------------------------------")
        print(f"XX  6D      {' '.join(map(str, foundation))}")
        print()
        for i in range(7):
            hidden_cards = ['XX' for _ in range(i)]
            shown_card = t[i][-1] if t[i] else '  '
            print(f"T{i}: {'  '.join(map(str, hidden_cards + [shown_card]))}")
        print("----------------------------------")
    except Exception as e:
        print(f"An error occurred: {e}")

def update(deck):
    place_deck(deck)

# Function to ask the user for input
def ask_user():
    try:
        print("""
What do you want to do?
D: Draw Card
F: Move Card from Draw to Foundation
P: Move Card from Draw to Tableux
T: Move Card from Tableaux to Tableaux
M: Move Card from Tableaux to Foundation
X: Move Card from Foundation to Tableux
E: End Game

Enter a letter for what you want to do: """, end='')
        user_input = str(input("")).lower()
        return user_input
    except Exception as e:
        print(f"An error occurred: {e}")


# Main function
def main():
    try:
        draw_pile = []  # Initialize draw pile as an empty list
        deck = get_shuffle_deck()  # Get a shuffled deck of cards

        place_deck(deck)
        while True:
            update(deck)
            user_input = ask_user() # Ask the user 
            get_input(user_input, draw_pile, deck)
    except Exception as e:
        print(f"An error occurred: {e}")

# Run the main function
if __name__ == "__main__":
    main()