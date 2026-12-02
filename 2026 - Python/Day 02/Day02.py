import time

instruction_map = {colour: 'roygbv'.index(colour) for colour in 'roygbv'}

def part1(input_lines):
    print(input_lines)
    instructions = [instruction_map[colour] for colour in input_lines[0]]
    print(instructions)
    position = 0
    distance = 0
    for instruction in instructions:
        if instruction <= position:
            distance += 6-position + instruction
            position = instruction
        elif instruction > position:
            distance += instruction - position
            position = instruction
    print(distance)


def part2(input_lines):
    print(input_lines)
    new_instructions = \
        ['r']*input_lines[0].count('r') +\
        ['v']*input_lines[0].count('v') +\
        ['b']*input_lines[0].count('b') +\
        ['g']*input_lines[0].count('g') +\
        ['y']*input_lines[0].count('y') +\
        ['o']*input_lines[0].count('o')
    print(new_instructions)
    part1([new_instructions])



if __name__ == '__main__':
    test = 0
    part = 2

    start_time = time.time()

    if test:
        inputLines = open("testInput.txt", "r").read().splitlines()
    else:
        inputLines = open("input.txt", "r").read().splitlines()

    if part == 1:
        part1(inputLines)
    elif part == 2:
        part2(inputLines)

    total_time = time.time() - start_time

    hours = int(total_time / 3600)
    minutes = int(total_time / 60)
    seconds = total_time % 60

    print(f"{hours:02.0f}:{minutes:02.0f}:{seconds:06.3f}")
