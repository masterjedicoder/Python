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

def setup():
    """This function sets up the game."""
    print(bold("Welcome to Tic-Tac-Toe!").center(62))
    print(italic("Here are the rules:"))
    print(("1."), "The game is played on a grid that's 3 squares by 3 squares.")
    print(("2."), "You are X, and the computer is O. Players take turns putting their marks in empty squares.")
    print(("3."), "The first player to get 3 of their marks in a row (up, down, across, or diagonally) is the winner.")
    print(("4."), "When all 9 squares are full, the game is over.")
    print(bubble_text("This game includes an AI opponent that uses advanced algorithms to make its moves. Good luck!").center(62))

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
    best_score = float('-inf')
    best_move = None
    for move in moves:
        row, col = moves[move]['place']
        if board[row][col] == ' ':
            board[row][col] = 'O'
            score = minimax(board, 0, False)
            board[row][col] = ' '  # undo move
            if score > best_score:
                best_score = score
                best_move = move
    return best_move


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

def check_win(board, player):
    win_positions = [[(0, 0), (0, 1), (0, 2)],[(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)], # Horizontal
                     
                     [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)], # Vertical
                     
                     [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]] # Diagonal
    for positions in win_positions:
        if all(board[x][y] == player for x, y in positions):
            return True
    return False

def minimax(board, depth, is_maximizing):
    # First, check if the game has ended and return the score
    if check_win(board, 'O'):  # if the computer has won
        return 1
    if check_win(board, 'X'):  # if the user has won
        return -1
    if ' ' not in [j for i in board for j in i]:  # if it's a tie
        return 0

    # If the game is not over, we need to consider future moves
    if is_maximizing:  # if it's the computer's turn
        best_score = float('-inf')  # start with a very low best score
        for move in moves:  # for each possible move
            row, col = moves[move]['place']
            if board[row][col] == ' ':  # if the move is legal
                board[row][col] = 'O'  # make the move
                score = minimax(board, depth + 1, False)  # calculate the score of this move
                board[row][col] = ' '  # undo the move
                best_score = max(score, best_score)  # if this move has a better score, it becomes the new best score
        return best_score  # return the best score we found
    else:  # if it's the user's turn
        best_score = float('inf')  # start with a very high best score
        for move in moves:  # for each possible move
            row, col = moves[move]['place']
            if board[row][col] == ' ':  # if the move is legal
                board[row][col] = 'X'  # make the move
                score = minimax(board, depth + 1, True)  # calculate the score of this move
                board[row][col] = ' '  # undo the move
                best_score = min(score, best_score)  # if this move has a worse score, it becomes the new best score
        return best_score  # return the best score we found




def main():
    player_wins = 0
    computer_wins = 0
    setup()
    while True:
        reset_board()
        setup_board()
        while True:
            # User's turn
            choice = user_goes()
            user_place(choice)
            setup_board()
            if check_win(board, 'X'):
                print("Congratulations! You have won the game.")
                player_wins += 1
                break
            elif if_board_full():
                print("The board is full. The game is a tie.")
                break
            # Computer's turn
            choice = comp_goes()
            comp_place(choice)
            setup_board()
            if check_win(board, 'O'):
                print("The computer has won the game.")
                computer_wins += 1
                break
            elif if_board_full():
                print("The board is full. The game is a tie.")
                break
        print(f"Player Wins: {player_wins}")
        print(f"Computer Wins: {computer_wins}")
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again not in ["y", "yes"]:
            print(f"Player Wins: {player_wins}")
            print(f"Computer Wins: {computer_wins}")
            if player_wins  == computer_wins:
                print("You Than You Tied With a Computer, Nice")
            elif player_wins < computer_wins:
                print("Ha! Imagine loosing to a computer, Wow!")
            elif player_wins > computer_wins:
                print("Okay then Nice You beat the bot. How many times did you play for that? Lol!")
            else:
                print("What are you doing man...")
            break

        

if __name__ == "__main__":
	main()