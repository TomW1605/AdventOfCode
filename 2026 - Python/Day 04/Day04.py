import time

def count_colours(line):
    return len(line) - line.count("?")


def part1(input_lines):
    print(input_lines)
    cost = 0
    for line in input_lines:
        # if count_colours(line) <= 1:
        #     cost += 1
        #     continue
        split_len = 1
        while split_len <= len(line):
            chunks = [line[ii:ii+split_len] for ii in range(0, len(line), split_len)]
            if len(chunks[-1]) < split_len:
                chunks[-1] += "?"*(split_len - len(chunks[-1]))
            valid = True
            for ii in range(0, split_len):
                column = [chunk[ii] for chunk in chunks]
                # print(column)
                valid = len(set(column) - {"?"}) <= 1
                if not valid:
                    break
            if valid:
                print(split_len)
                cost += split_len
                break
            split_len += 1
    print(cost)


def part2(input_lines):
    print(input_lines)
    part1([''.join(input_lines)])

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
