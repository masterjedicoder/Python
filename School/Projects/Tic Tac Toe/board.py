board = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
]

def place_board():
    for i in range(len(board)):
        for j in range(len(board[i])):
            print(board[i][j], end = ' | ' if j < len(board[i]) - 1 else '')
        if i < len(board) - 1:
            print('\n' + '-'*10)
    print()

def update_board(row, col, player):
    if board[row][col] == ' ':
        board[row][col] = player