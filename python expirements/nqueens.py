SIZE = 4

grid = [[0] * SIZE for _ in range(SIZE)]

def can_place(grid, r, c):
    for k in range(c):
        if grid[r][k] == 1:
            return False

    i, j = r, c
    while i >= 0 and j >= 0:
        if grid[i][j] == 1:
            return False
        i -= 1
        j -= 1

    i, j = r, c
    while i < SIZE and j >= 0:
        if grid[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def place_queens(grid, c):
    if c >= SIZE:
        return True

    for r in range(SIZE):
        if can_place(grid, r, c):
            grid[r][c] = 1
            if place_queens(grid, c + 1):
                return True
            grid[r][c] = 0

    return False


if place_queens(grid, 0):
    print("Solution Found:\n")
    for row in grid:
        print(row)
else:
    print("No Solution Exists")
