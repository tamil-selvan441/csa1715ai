# 14. Alpha-Beta pruning algorithm for gaming
import math


def alpha_beta(depth, index, maximizing, values, alpha, beta, max_depth):
    if depth == max_depth:
        visited.append(values[index])
        return values[index]
    best = -math.inf if maximizing else math.inf
    for child in range(2):
        value = alpha_beta(depth + 1, index * 2 + child, not maximizing,
                           values, alpha, beta, max_depth)
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if beta <= alpha:
            break                       # prune the remaining branch
    return best


leaves = [3, 5, 6, 9, 1, 2, 0, -1]      # leaf values of a binary game tree
visited = []
result = alpha_beta(0, 0, True, leaves, -math.inf, math.inf, 3)
print("Leaf values     :", leaves)
print("Optimal value   :", result)
print("Leaves evaluated:", visited)
print("Leaves pruned   :", len(leaves) - len(visited))
