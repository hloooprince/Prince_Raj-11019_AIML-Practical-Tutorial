# Practical 24: Alpha-Beta Pruning on a Game Tree
def alphabeta(node, depth, alpha, beta, is_max, tree):
    if isinstance(node, int): return node
    if is_max:
        v = -10**9
        for child in node:
            v = max(v, alphabeta(child, depth+1, alpha, beta, False, tree))
            alpha = max(alpha, v)
            if beta <= alpha: break
        return v
    else:
        v = 10**9
        for child in node:
            v = min(v, alphabeta(child, depth+1, alpha, beta, True, tree))
            beta = min(beta, v)
            if beta <= alpha: break
        return v

game_tree = [[3, 5, 6], [9, 1, 2], [0, -1, 4]]
print("Optimal value (Alpha-Beta):", alphabeta(game_tree, 0, -10**9, 10**9, True, game_tree))
