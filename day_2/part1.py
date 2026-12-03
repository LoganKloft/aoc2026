from pathlib import Path

order = 'roygbv'
def get_distance(current_color, next_color) -> int:
    if current_color == next_color:
        return len(order)
    
    distance = 0
    i = 0
    while order[i] != current_color: 
        i += 1

    while current_color != next_color:
        distance += 1
        i = (i + 1) % len(order)
        current_color = order[i]
    
    return distance

with open(Path(__file__).with_name("input.txt")) as input:
    instructions = input.readline()
    total_distance = 0
    current_color = 'r'
    for instruction in instructions:
        distance = get_distance(current_color, instruction)
        total_distance += distance
        current_color = instruction
    print(total_distance)
