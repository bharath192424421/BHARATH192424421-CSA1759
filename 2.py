N = 8

def safe(board, r, c):
    for i in range(r):
        if board[i] == c or abs(board[i] - c) == abs(i - r):
            return False
    return True

def solve(board, r):
    if r == N:
        print(board)
        return True

    for c in range(N):
        if safe(board, r, c):
            board[r] = c
            if solve(board, r + 1):
                return True
            board[r] = -1

board = [-1] * N
solve(board, 0)
