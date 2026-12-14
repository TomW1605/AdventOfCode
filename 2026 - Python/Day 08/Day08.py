import time

def part1(input_lines):
    print(input_lines)

    seed = input_lines[0].split(" ")[-1]
    pass_start = int(input_lines[1].split(" ")[-1])
    pass_len = int(input_lines[2].split(" ")[-1])
    ii = 0
    while len(seed) < pass_start + pass_len:
        seed += seed[ii:ii+ii+1][::-1]
        ii += 1
        print(seed)
    print(seed[pass_start-1:pass_start-1 + pass_len])

def part2(input_lines):
    print(input_lines)

    seed = input_lines[0].split(" ")[-1]
    pass_start = int(input_lines[1].split(" ")[-1])+100000000000000
    pass_len = int(input_lines[2].split(" ")[-1])
    ii = 0
    while len(seed) < pass_start + pass_len:
        seed += seed[ii:ii+ii+1][::-1]
        ii += 1
        print(seed)
    print(seed[pass_start-1:pass_start-1 + pass_len])

if __name__ == '__main__':
    test = 1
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
