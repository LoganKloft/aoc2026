from pathlib import Path

def square(grid, i, j, length):
    if i + length >= len(grid):
        return False
    if j + length >= len(grid[i]):
        return False

    return grid[i][j] == grid[i + length][j] == grid[i][j + length] == grid[i + length][j + length] == '#'

with open(Path(__file__).with_name("input.txt")) as input:
    grid = []
    for line in input:
        grid.append(line)

    squares = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            for k in range(1, len(grid)):
                if square(grid, i, j, k):
                    squares += 1

    print(squares)