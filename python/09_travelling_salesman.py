# 9. Travelling Salesman Problem (tries every possible tour)
from itertools import permutations


def tsp(dist, start=0):
    others = [c for c in range(len(dist)) if c != start]
    best_cost, best_tour = float("inf"), None
    for order in permutations(others):
        tour = (start,) + order + (start,)
        cost = sum(dist[tour[i]][tour[i + 1]] for i in range(len(tour) - 1))
        if cost < best_cost:
            best_cost, best_tour = cost, tour
    return best_cost, best_tour


cities = ["A", "B", "C", "D"]
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0],
]

cost, tour = tsp(distance)
print("Shortest tour:", " -> ".join(cities[i] for i in tour))
print("Minimum cost:", cost)
