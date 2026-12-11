import time

def print_grid(grid):
    corner = [key for key, value in grid.items() if len(value) == 2][0]



def part1(input_lines):
    print(input_lines)
    grid = {}
    for line in input_lines:
        node_id, neighbors = line.split("-")
        neighbors = neighbors.split(",")
        if node_id not in grid:
            grid[node_id] = set(neighbors)
        else:
            grid[node_id].update(neighbors)
        for neighbor in neighbors:
            if neighbor not in grid:
                grid[neighbor] = set(node_id)
            else:
                grid[neighbor].add(node_id)

    print(grid)


def part2(input_lines):
    print(input_lines)

if __name__ == '__main__':
    test = 1
    part = 1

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
