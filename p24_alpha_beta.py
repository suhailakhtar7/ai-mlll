# Practical 24: Alpha-Beta pruning vs plain Min-Max
import math

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
count = 0

def minimax(node, maxing):
    global count
    if isinstance(node, int):
        count += 1
        return node
    values = [minimax(c, not maxing) for c in node]
    return max(values) if maxing else min(values)

def alphabeta(node, maxing, alpha=-math.inf, beta=math.inf):
    global count
    if isinstance(node, int):
        count += 1
        return node
    best = -math.inf if maxing else math.inf
    for child in node:
        v = alphabeta(child, not maxing, alpha, beta)
        if maxing:
            best = max(best, v); alpha = max(alpha, best)
        else:
            best = min(best, v); beta = min(beta, best)
        if alpha >= beta:
            print("Pruned remaining branches of", node)
            break
    return best

for name, fn in [("Min-Max", minimax), ("Alpha-Beta", alphabeta)]:
    count = 0
    value = fn(tree, True)
    print(f"{name}: value = {value}, leaves evaluated = {count}\n")
