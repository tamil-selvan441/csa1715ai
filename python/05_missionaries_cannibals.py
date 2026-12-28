# 5. Missionaries and Cannibals problem using BFS
from collections import deque

# State: (missionaries on left, cannibals on left, boat) ; boat 1 = left bank
START, GOAL = (3, 3, 1), (0, 0, 0)
MOVES = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]


def is_valid(m, c):
    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False
    left_ok = m == 0 or m >= c
    right_ok = m == 3 or (3 - m) >= (3 - c)
    return left_ok and right_ok


def solve():
    queue = deque([[START]])
    visited = {START}
    while queue:
        path = queue.popleft()
        m, c, boat = path[-1]
        if path[-1] == GOAL:
            return path
        sign = -1 if boat == 1 else 1
        for dm, dc in MOVES:
            new = (m + sign * dm, c + sign * dc, 1 - boat)
            if is_valid(new[0], new[1]) and new not in visited:
                visited.add(new)
                queue.append(path + [new])
    return None


path = solve()
print("Left bank     Right bank    Boat")
for m, c, boat in path:
    print(f"{m}M {c}C         {3 - m}M {3 - c}C         {'Left' if boat else 'Right'}")
print("Total crossings:", len(path) - 1)
