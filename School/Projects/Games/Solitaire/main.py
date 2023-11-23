import random
import pydeck


def Draw_Card(draw_pile, deck):
    if deck:  # Check if there are cards left in the deck
        draw_pile.append(draw_card(deck))
    else:
        print("The deck is empty.")

def Move_Card_from_Draw_to_Foundation():
    pass

def Move_Card_from_Draw_to_Tableux():
    pass

def Move_Card_from_Tableaux_to_Tableaux():
    pass

def Move_Card_from_Tableaux_to_Foundation():
    pass

def Move_Card_from_Foundation_to_Tableux():
    pass

def End_Game():
    pass

def draw_card():
    pass


inputs = {
    'd': lambda: Draw_Card(draw_pile, deck), # Draw Card
    'f': Move_Card_from_Draw_to_Foundation, # Move Card from Draw to Foundation
    'p': Move_Card_from_Draw_to_Tableux, # Move Card from Draw to Tableux
    't': Move_Card_from_Tableaux_to_Tableaux, # Move Card from Tableaux to Tableaux
    'm': Move_Card_from_Tableaux_to_Foundation, # Move Card from Tableaux to Foundation
    'x': Move_Card_from_Foundation_to_Tableux, # Move Card from Foundation to Tableux
    'e': End_Game # End Game
}

def get_shuffle_deck():
    shuffled_deck = pydeck.shuffle(pydeck.deck)
    return shuffled_deck
    #return [random.choice(deck) for _ in range(num)]

def draw_card(deck):
    return deck.pop(0)

def place_deck():
    deck = get_shuffle_deck()
    t = [[draw_card(deck) for _ in range(i)] for i in range(1, 8)]
    foundation = ['F0', 'F1', 'F2', 'F3']
    print("----------------------------------")
    print(f"XX  6D      {' '.join(foundation)}")
    print()
    for i in range(7):
        hidden_cards = ['XX' for _ in range(i)]
        shown_card = t[i][-1] if t[i] else '  '
        print(f"T{i}: {'  '.join(hidden_cards + [shown_card])}")
    print("----------------------------------")

def ask_user():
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
    user_input = input("").lower()
    return user_input


def main():
    place_deck()
    ask_user()

if __name__ == "__main__":
    main()