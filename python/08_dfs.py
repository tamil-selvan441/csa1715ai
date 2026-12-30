# 8. Depth First Search (DFS)


def dfs(graph, node, visited):
    visited.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited


graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}

print("DFS traversal:", " -> ".join(dfs(graph, "A", [])))
