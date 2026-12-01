import math
import time

def part1(input_lines):
    print(input_lines)
    print(math.prod([frequency[0] for frequency in sorted({id: [int(line) for line in input_lines].count(id) for id in [int(line) for line in input_lines]}.items(), reverse=True, key=lambda x: x[1])][:3]))

def part2(input_lines):
    print(input_lines)
    print(math.prod([frequency[0] for frequency in sorted({id: [int(line) for line in input_lines].count(id) for id in [int(line) for line in input_lines]}.items(), reverse=True, key=lambda x: x[1])][-3:]))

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
