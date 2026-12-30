# 11. Map Coloring as a Constraint Satisfaction Problem (map of Australia)
neighbours = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": [],
}
colors = ["Red", "Green", "Blue"]


def backtrack(assignment):
    if len(assignment) == len(neighbours):
        return assignment
    region = next(r for r in neighbours if r not in assignment)
    for color in colors:
        # Constraint: neighbouring regions must have different colors
        if all(assignment.get(n) != color for n in neighbours[region]):
            assignment[region] = color
            if backtrack(assignment):
                return assignment
            del assignment[region]
    return None


solution = backtrack({})
if solution is None:
    print("No solution")
else:
    for region, color in solution.items():
        print(region, ":", color)
