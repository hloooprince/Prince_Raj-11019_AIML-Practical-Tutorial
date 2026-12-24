# Practical 23: Tic-Tac-Toe Min-Max Agent
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for a, c, d in wins:
        if b[a] == b[c] == b[d] != ' ': return b[a]
    return 'D' if ' ' not in b else None

def minmax(b, is_max):
    w = winner(b)
    if w == 'X': return 1
    if w == 'O': return -1
    if w == 'D': return 0
    best = -2 if is_max else 2
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'X' if is_max else 'O'
            val = minmax(b, not is_max)
            b[i] = ' '
            best = max(best, val) if is_max else min(best, val)
    return best

board = ['X','O','X','O','X',' ',' ',' ',' ']
print("Min-Max score for X:", minmax(board, True))
