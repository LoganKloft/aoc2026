from pathlib import Path


def get_instruction_length(line: str):
    length = 1

    while length < len(line):
        instructions = '?' * length
        barcode = line
        if len(barcode) % length:
            barcode += '?' * (length - (len(barcode) % length))

        invalid_instruction = False
        for i in range(0, len(barcode), len(instructions)):
            for j in range(len(instructions)):
                if barcode[i + j] == '?' or instructions[j] == barcode[i + j]:
                    continue
                elif instructions[j] == '?':
                    instructions = instructions[:j] + barcode[i + j] + instructions[j + 1:]
                else:
                    invalid_instruction = True
                    break

            if invalid_instruction:
                break

        if not invalid_instruction:
            break

        length += 1

    return length

with open(Path(__file__).with_name("input.txt")) as input:
    total_instructions = 0
    barcode = ''
    for line in input:
        barcode += line.strip()

    total_instructions += get_instruction_length(barcode)
    print(total_instructions)