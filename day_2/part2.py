from pathlib import Path

order = 'roygbv'
idx = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}

def get_next_waypoint(current_waypoint, count):
    current_waypoint_idx = 0
    while order[current_waypoint_idx] != current_waypoint: 
        current_waypoint_idx += 1
    
    for i in range(len(order), 0, -1):
        next_waypoint_idx = (current_waypoint_idx + i) % len(order)
        next_waypoint = order[next_waypoint_idx]
        if next_waypoint in count and count[next_waypoint] > 0:
            count[next_waypoint] -= 1
            return next_waypoint, i

    return 'a', -1


with open(Path(__file__).with_name("input.txt")) as input:
    instructions = input.readline()

    count = {}
    for instruction in  instructions:
        if instruction not in count:
            count[instruction] = 0
        count[instruction] += 1

    current_waypoint = 'r'
    total_waypoints = len(instructions)

    total_distance = 0
    while total_waypoints > 0:
        next_waypoint, distance_to_next_waypoint = get_next_waypoint(current_waypoint, count)
        total_distance += distance_to_next_waypoint
        current_waypoint = next_waypoint
        total_waypoints -= 1

    print(total_distance)

