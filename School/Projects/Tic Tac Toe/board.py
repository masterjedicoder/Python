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
        
def reset_board():
    for i in range(len(board)):
        for j in range(len(board[i])):
            board[i][j] = ' '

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