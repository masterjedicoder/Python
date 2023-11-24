import random

from board import *

players = ["user", "computer"]

moves = {
	'tl': {'place': (0, 0), 'full_name': 'top_left'},
	'tc': {'place': (0, 1), 'full_name': 'top_center'},
	'tr': {'place': (0, 2), 'full_name': 'top_right'},
	'ml': {'place': (1, 0), 'full_name': 'middle_left'},
	'mc': {'place': (1, 1), 'full_name': 'middle_center'},
	'mr': {'place': (1, 2), 'full_name': 'middle_right'},
	'bl': {'place': (2, 0), 'full_name': 'bottom_left'},
	'bc': {'place': (2, 1), 'full_name': 'bottom_center'},
	'br': {'place': (2, 2), 'full_name': 'bottom_right'}
}


def printl():
	print("\n")
	print("============")
	print("\n")

# update_board(0, 0, 'X')

def who_goes_first():
	return random.choice(players)

def setup_board():
	printl()
	place_board()
	printl()

def user_goes():
    while True:
        print("""
Where would like to place it?
Your Options are:
tl - top_left : tc - top_center : tr - top_right
ml - middle_left : mc - middle_center : mr - middle_right
bl - bottom_left : bc - bottom_center : br - bottom_right
        """)
        choice = input("Your choice? ").lower()
        if choice in moves and board[moves[choice]['place'][0]][moves[choice]['place'][1]] == ' ':
            return choice
        else:
            print("Invalid choice. Please try again.")

def user_place(choice):
    if choice in moves:
        row, col = moves[choice]['place']
        if board[row][col] == ' ':
            update_board(row, col, 'X')
        else:
            print("This square is already full. Please try again.")
    else:
        print("Invalid choice. Please try again.")
  
def comp_goes():
    available_moves = [move for move in moves if board[moves[move]['place'][0]][moves[move]['place'][1]] == ' ']
    if available_moves:
        return random.choice(available_moves)
    else:
        return None

def comp_place(choice):
    if choice:
        row, col = moves[choice]['place']
        if board[row][col] == ' ':
            update_board(row, col, 'O')
        else:
            print("This square is already full. The computer will try again.")
            choice = comp_goes()
            comp_place(choice)
        
        
def if_board_full():
    for row in board:
        if ' ' in row:
            return False
    return True


def main():
    while True:
        setup_board()
        while True:
            # User's turn
            choice = user_goes()
            user_place(choice)
            setup_board()
            if if_board_full():
                print("The board is full. The game is a tie.")
                break
            # Computer's turn
            choice = comp_goes()
            comp_place(choice)
            setup_board()
            if if_board_full():
                print("The board is full. The game is a tie.")
                break
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again != "y" or "yes":
            break




if __name__ == "__main__":
	main()