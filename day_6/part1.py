import re
from pathlib import Path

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

    while len(neighbors) > 1:
        neighbors_trim_mask = {}
        for node, adjacent_neighbors in neighbors.items():
            if len(adjacent_neighbors) < 4:
                neighbors_trim_mask[node] = True
            else:
                neighbors_trim_mask[node] = False

        for node, trim in neighbors_trim_mask.items():
            if trim:
                adjacent_neighbors = neighbors[node]
                for neighbor in adjacent_neighbors:
                    neighbors[neighbor].remove(node)
                
                del neighbors[node]

    print(neighbors)
