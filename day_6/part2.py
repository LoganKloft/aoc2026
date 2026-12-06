import re
from pathlib import Path


def build_grid(neighbors, grid):

    # find corner
    corner_node = None
    for node, adjacent_neighbors in neighbors.items():
        if len(adjacent_neighbors) == 2:
            corner_node = node
            break

    # go right
    j = 0
    grid[0][j] = corner_node
    adjacent_neighbors = neighbors[corner_node]
    del neighbors[corner_node]
    j += 1
    next_node = adjacent_neighbors.pop()
    while len(neighbors[next_node]) == 3:
        # print(next_node, adjacent_neighbors, neighbors)
        grid[0][j] = next_node
        adjacent_neighbors = neighbors[next_node]
        del neighbors[next_node]
        j += 1
        for node in adjacent_neighbors:
            if node in neighbors and len(neighbors[node]) < 4:
                next_node = node
    
    grid[0][j] = next_node
    del neighbors[next_node]

    # go down
    for i in range(len(grid) - 1):
        for j in range(len(grid)):
            node_above = grid[i][j]
            for node, adjacent_neighbors in neighbors.items():
                if node_above in adjacent_neighbors:
                    grid[i + 1][j] = node
                    del neighbors[node]
                    break

def rotate(grid):
    for i in range(len(grid)):
        for j in range(i + 1, len(grid)):
            grid[i][j], grid[j][i] = grid[j][i], grid[i][j]
    for row in grid:
        row.reverse()

def reflect(grid):
    for i in range(len(grid)):
        for j in range(len(grid) // 2):
            grid[i][j], grid[i][len(grid) - j - 1] = grid[i][len(grid) - j - 1], grid[i][j]

def check_coords(grid, id1, x1, y1, id2, x2, y2):
    dx = x1 - x2
    dy = y1 - y2

    local_x1, local_x2, local_y1, local_y2 = 0, 0, 0, 0
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == id1:
                local_x1 = i
                local_y1 = j
            elif grid[i][j] == id2:
                local_x2 = i
                local_y2 = j

    local_dx = local_x1 - local_x2
    local_dy = local_y1 - local_y2

    return local_dx == dx and local_dy == dy

def get_i_j_of_id(grid, id):
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == id:
                return i,j
    return -1,-1    

def rotate_and_reflect_grid(grid):
    for i in range(4):
        rotate(grid)
        if check_coords(grid, '1', 47, 30, '2', 29, 59):
            return get_i_j_of_id(grid, '2026')
        
    reflect(grid)
        
    for i in range(4):
        rotate(grid)
        if check_coords(grid, '1', 47, 30, '2', 29, 59):
            return get_i_j_of_id(grid, '2026')

    return -1,-1

with open(Path(__file__).with_name("input.txt")) as input:
    neighbors = {}
    for line in input:
        nodes = re.split(r"[-,]", line.strip())

        if nodes[0] not in neighbors:
            neighbors[nodes[0]] = set()

        for i in range(1, len(nodes)):
            if nodes[i] not in neighbors:
                neighbors[nodes[i]] = set()

            neighbors[nodes[0]].add(nodes[i])
            neighbors[nodes[i]].add(nodes[0])

    n = int((len(neighbors)) ** 0.5)
    grid = [['0'] * n for _ in range(n)]
    build_grid(neighbors, grid)
    i1, j1 = rotate_and_reflect_grid(grid)
    i2, j2 = get_i_j_of_id(grid, '1')
    i3, j3 = 47, 30
    di, dj = i1 - i2, j1 - j2
    print(i3 + di, j3 + dj)
    
