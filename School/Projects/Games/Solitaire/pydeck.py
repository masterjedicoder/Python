import random

suits = ['\u2665', '\u2666', '\u2663', '\u2660']  # Hearts, Diamonds, Clubs, Spades
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

deck = [rank + suit for suit in suits for rank in ranks]

def shuffle(deck):
    random.shuffle(deck)
    return deck
shuffle(deck)

def draw_card(deck):
    return deck.pop(0)