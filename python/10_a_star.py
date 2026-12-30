# 10. A* algorithm: f(n) = g(n) + h(n)
import heapq


def a_star(graph, h, start, goal):
    queue = [(h[start], 0, start, [start])]
    best = {start: 0}
    while queue:
        _, g, node, path = heapq.heappop(queue)
        if node == goal:
            return path, g
        for neighbour, cost in graph[node].items():
            new_g = g + cost
            if new_g < best.get(neighbour, float("inf")):
                best[neighbour] = new_g
                heapq.heappush(queue, (new_g + h[neighbour], new_g,
                                       neighbour, path + [neighbour]))
    return None, float("inf")


graph = {
    "S": {"A": 1, "B": 4},
    "A": {"B": 2, "C": 5, "G": 12},
    "B": {"C": 2},
    "C": {"G": 3},
    "G": {},
}
heuristic = {"S": 7, "A": 6, "B": 4, "C": 2, "G": 0}

path, cost = a_star(graph, heuristic, "S", "G")
if path is None:
    print("No path found")
else:
    print("Path:", " -> ".join(path))
    print("Cost:", cost)
