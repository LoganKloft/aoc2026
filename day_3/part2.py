from pathlib import Path

def square(grid, i, j, di, dj):
    p1 = [i, j]
    p2 = [p1[0] + di, p1[1] + dj]
    p3 = [p2[0] + dj, p2[1] - di]
    p4 = [p3[0] - di, p3[1] - dj]

    points = [p1, p2, p3, p4]
    for point in points:
        if point[0] < 0 or point[0] >= len(grid):
            return False
        if point[1] < 0 or point[1] >= len(grid[0]):
            return False

    return grid[p1[0]][p1[1]] == grid[p2[0]][p2[1]] == grid[p3[0]][p3[1]] == grid[p4[0]][p4[1]] == '#'

with open(Path(__file__).with_name("input.txt")) as input:
    grid = []
    for line in input:
        grid.append(line.strip())

    squares = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != '#':
                continue

            for k in range(i + 1, len(grid)):
                for l in range(j, len(grid[i])):
                    if grid[k][l] == '#' and square(grid, i, j, k - i, l - j):
                            squares += 1
    print(squares)
