# 2. 8-Queens problem using backtracking
N = 8


def is_safe(queens, row, col):
    # queens[r] is the column of the queen placed in row r
    for r in range(row):
        if queens[r] == col or abs(queens[r] - col) == row - r:
            return False
    return True


def solve(row, queens):
    if row == N:
        return True
    for col in range(N):
        if is_safe(queens, row, col):
            queens.append(col)
            if solve(row + 1, queens):
                return True
            queens.pop()                # backtrack
    return False


queens = []
if solve(0, queens):
    for col in queens:
        print(" ".join("Q" if c == col else "." for c in range(N)))
else:
    print("No solution")
