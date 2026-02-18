# Tic Tac Toe using Minimax

import math

board = [
    ['X', 'O', 'X'],
    ['O', 'O', 'X'],
    [' ', ' ', ' ']
]

# Print board
def print_board(board):
    for row in board:
        print(row)

# Check winner
def check_winner(board):
    # Rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != ' ':
            return row[0]
    
    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != ' ':
            return board[0][col]
    
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != ' ':
        return board[0][0]
    
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != ' ':
        return board[0][2]
    
    return None

# Check if moves left
def is_moves_left(board):
    for row in board:
        if ' ' in row:
            return True
    return False

# Minimax function
def minimax(board, depth, isMax):
    winner = check_winner(board)
    
    if winner == 'X':
        return 10
    if winner == 'O':
        return -10
    if not is_moves_left(board):
        return 0
    
    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    best = max(best, minimax(board, depth+1, False))
                    board[i][j] = ' '
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    best = min(best, minimax(board, depth+1, True))
                    board[i][j] = ' '
        return best

# Find best move
bestVal = -math.inf
bestMove = (-1, -1)

for i in range(3):
    for j in range(3):
        if board[i][j] == ' ':
            board[i][j] = 'X'
            moveVal = minimax(board, 0, False)
            board[i][j] = ' '
            
            if moveVal > bestVal:
                bestMove = (i, j)
                bestVal = moveVal

print("Best Move for X:", bestMove)

board[bestMove[0]][bestMove[1]] = 'X'

print("\nBoard After AI Move:")
print_board(board)
