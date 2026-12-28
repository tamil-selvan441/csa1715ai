# 3. Water Jug problem using BFS
from collections import deque


def water_jug(a, b, target):
    queue = deque([(0, 0)])
    parent = {(0, 0): None}
    while queue:
        state = queue.popleft()
        x, y = state
        if x == target or y == target:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        to_b = min(x, b - y)            # amount poured from A to B
        to_a = min(y, a - x)            # amount poured from B to A
        for new in [(a, y), (x, b),                 # fill
                    (0, y), (x, 0),                 # empty
                    (x - to_b, y + to_b),           # A -> B
                    (x + to_a, y - to_a)]:          # B -> A
            if new not in parent:
                parent[new] = state
                queue.append(new)
    return None


jug_a, jug_b, target = 4, 3, 2
print(f"Jug A = {jug_a} L, Jug B = {jug_b} L, Target = {target} L")
path = water_jug(jug_a, jug_b, target)
if path is None:
    print("No solution")
else:
    print("(Jug A, Jug B)")
    for state in path:
        print(state)
