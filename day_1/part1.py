from pathlib import Path

with open(Path(__file__).with_name("input.txt")) as input:
    ids = {}
    for line in input:
        id = int(line)
        if id not in ids:
            ids[id] = 0
        ids[id] += 1

    ids_list = list(ids.items())
    ids_list.sort(key = lambda x: x[1])
    print(ids_list[-3][0] * ids_list[-2][0] * ids_list[-1][0])