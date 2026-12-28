# 1. 8-Puzzle problem using A* search (Manhattan distance heuristic)
import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)      # 0 is the blank tile


def heuristic(state):
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            goal = tile - 1
            total += abs(i // 3 - goal // 3) + abs(i % 3 - goal % 3)
    return total


def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(8) for j in range(i + 1, 8)
                     if tiles[i] > tiles[j])
    return inversions % 2 == 0


def neighbours(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for name, dr, dc in (("Up", -1, 0), ("Down", 1, 0),
                         ("Left", 0, -1), ("Right", 0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            new[blank], new[r * 3 + c] = new[r * 3 + c], new[blank]
            yield name, tuple(new)


def solve(start):
    if not is_solvable(start):
        return None
    queue = [(heuristic(start), 0, start, [("Start", start)])]
    best = {start: 0}
    while queue:
        _, g, state, path = heapq.heappop(queue)
        if state == GOAL:
            return path
        for move, new in neighbours(state):
            if g + 1 < best.get(new, float("inf")):
                best[new] = g + 1
                heapq.heappush(queue, (g + 1 + heuristic(new), g + 1, new,
                                       path + [(move, new)]))
    return None


start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

solution = solve(start)
if solution is None:
    print("This puzzle cannot be solved")
else:
    for move, state in solution:
        print(move)
        for i in range(0, 9, 3):
            print(*[t if t else "_" for t in state[i:i + 3]])
        print()
    print("Solved in", len(solution) - 1, "moves")
