import random

comp_state = ''
player_state = ''

def welcome_prompt():
    print("ROCK PAPER SCISSORS LIZARD SPOCK")        
    print(f"Rules: Scissors cuts paper, Paper covers rock, Rock crushes lizard, Lizard poisons Spock, Spock smashes scissors, Scissors decapitates lizard, Lizard eats paper, Paper disproves Spock, Spock vaporizes rock, Rock crushes scissors")

def player_move():
    player = input("Pick either Rock, Paper, Scissors, Lizard or Spock: ").casefold()
    
    if player == ("Rock"):
        print("You used Rock!") 
        player_state = 'rock'

    elif player == ("Paper"):        
        print("You used Paper!")
        player_state = 'paper'

    elif player == ("Scissors"):
        print("You used Scissors!")
        player_state = 'scissors'
    
    elif player == ("Lizard"):
        print("You used Lizard!")
        player_state = 'lizard'
    
    elif player == ("Spock"):
        print("You used Spock!")
        player_state = 'spock'

    else:
        print("Invalid input, please use givin inputs")
        return player_move()

def comp_move():
    comp = random.randint(0, 4)
    
    if comp == 0:
        print("Computer used Rock!")
        comp_state = 'rock'
    elif comp == 1:
        print("Computer used Scissors!")
        comp_state = 'sissors'
    elif comp == 2:
        print("Computer used Paper!")
        comp_state = 'paper'
    elif comp == 3:
        print("Computer used Lizard!")
        comp_state = 'lizard'
    elif comp == 4:
        print("Computer used Spock!")
        comp_state = 'spock'
    
def compare_moves(player_move, comp_move):
    if comp_state == player_state:
        print("It's a tie!")
        print(f"{player_state} is equal to {comp_state}")


states = ["rock", "paper", "scissors", "spock", "lizard"]
#comp = states[random.randint(0, 3)]
comp = random.choice(states)

running = True
while running:
    player = input("Pick either Rock, Paper, Scissors, Lizard or Spock: ").casefold()
    
    print(f"\nYou chose {player}, computer chose {comp}.")
    
    if player == comp:
        print("There is a Tie!")
    #elif player == 
    
    running = False