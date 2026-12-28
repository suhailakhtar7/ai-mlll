# Practical 23: Tic-Tac-Toe with Min-Max (you = O, agent = X)
from functools import lru_cache

WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def moves(b, p):
    return [(i, b[:i] + p + b[i+1:]) for i in range(9) if b[i] == " "]

@lru_cache(maxsize=None)
def minimax(b, player):
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if " " not in b:
        return 0
    scores = [minimax(n, "O" if player == "X" else "X") for _, n in moves(b, player)]
    return max(scores) if player == "X" else min(scores)

def show(b):
    for r in range(0, 9, 3):
        print(" | ".join(b[i] if b[i] != " " else str(i + 1) for i in range(r, r + 3)))
    print()

def play():
    b = " " * 9
    while not winner(b) and " " in b:
        show(b)
        move = input("Your move (1-9): ").strip()
        if move not in list("123456789") or b[int(move) - 1] != " ":
            print("Invalid move")
            continue
        i = int(move) - 1
        b = b[:i] + "O" + b[i+1:]
        if not winner(b) and " " in b:
            b = max(moves(b, "X"), key=lambda m: minimax(m[1], "O"))[1]
    show(b)
    print("Winner:", winner(b) or "Draw")

if __name__ == "__main__":
    play()
