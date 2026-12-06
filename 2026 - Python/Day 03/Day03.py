import math
import time
from itertools import combinations
from math import sqrt

from tqdm import tqdm

def part1(input_lines):
    print(input_lines)
    grid = [list(line) for line in input_lines]
    print(grid)
    count = 0
    for ii in range(len(grid)):
        for jj in range(len(grid[0])):
            if grid[ii][jj] == '#':
                for xx in range(jj+1, len(grid[0])):
                    if grid[ii][xx] == '#':
                        for yy in range(ii+1, len(grid)):
                            if grid[yy][xx] == '#':
                                if grid[yy][jj] == '#':
                                    if xx-jj == yy-ii:
                                        count += 1
    print(count)


def point_dist(p1, p2) -> float:
    # return (p1[0] - p2[0]) + (p1[1] - p2[1])
    return sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


def vector(p1, p2) -> tuple:
    return (p2[0] - p1[0], p2[1] - p1[1])


def print_grid(input_lines, possible_square):
    grid = [list(line) for line in input_lines]
    ii = 0
    for pos in possible_square:
        grid[pos[0]][pos[1]] = str(ii)
        ii += 1
    grid_str = '\n'.join([''.join(row) for row in grid])
    print('\n')
    print(grid_str)
    print('\n')
    return grid_str


def part2(input_lines):
    print(input_lines)
    trees = []
    for ii in range(len(input_lines)):
        for jj in range(len(input_lines[0])):
            if input_lines[ii][jj] == '#':
                trees.append((ii, jj))
    print(trees)
    count = 0
    with tqdm(combinations(trees, 4), total=math.comb(len(trees), 4)) as pbar:
        pbar.set_postfix(squares=count)
        for poss in pbar:
            # vect0_1 = vector(poss[0], poss[1])
            # vect0_2 = vector(poss[0], poss[2])
            # vect1_2 = vector(poss[1], poss[2])
            #
            # pair = (vect0_1, vect0_2)
            # if pair[0][0] == pair[1][1] and pair[0][1] == -pair[1][0]:
            #     if (poss[0][0] + pair[0][0] + pair[1][0], poss[0][1] + pair[0][1] + pair[1][1]) == poss[3]:
            #         print_grid(input_lines, poss)
            #         count += 1
            #
            # pair = (vect0_1, vect1_2)
            # if pair[0][0] == pair[1][1] and pair[0][1] == -pair[1][0]:
            #     if (poss[1][0] + pair[0][0] + pair[1][0], poss[1][1] + pair[0][1] + pair[1][1]) == poss[3]:
            #         print_grid(input_lines, poss)
            #         count += 1
            #
            # pair = (vect0_2, vect1_2)
            # if pair[0][0] == pair[1][1] and pair[0][1] == -pair[1][0]:
            #     if (poss[2][0] + pair[0][0] + pair[1][0], poss[2][1] + pair[0][1] + pair[1][1]) == poss[3]:
            #         print_grid(input_lines, poss)
            #         count += 1

            dist0_1 = point_dist(poss[0], poss[1])
            dist0_2 = point_dist(poss[0], poss[2])
            dist0_3 = point_dist(poss[0], poss[3])

            if dist0_1 == dist0_2 and dist0_3 > dist0_1:
                dist2_1 = point_dist(poss[2], poss[1])
                if dist0_3 == dist2_1:
                    dist3_1 = point_dist(poss[3], poss[1])
                    dist3_2 = point_dist(poss[3], poss[2])
                    if dist0_1 == dist0_2 and dist0_2 == dist3_1 and dist3_1 == dist3_2 and dist3_2 == dist0_1:
                        # print_grid(input_lines, poss)
                        count += 1
                        pbar.set_postfix(squares=count)

            if dist0_1 == dist0_3 and dist0_2 > dist0_1:
                dist3_1 = point_dist(poss[3], poss[1])
                if dist0_2 == dist3_1:
                    dist2_1 = point_dist(poss[2], poss[1])
                    dist2_3 = point_dist(poss[2], poss[3])
                    if dist0_1 == dist0_3 and dist0_3 == dist2_1 and dist2_1 == dist2_3 and dist2_3 == dist0_1:
                        # print_grid(input_lines, poss)
                        count += 1
                        pbar.set_postfix(squares=count)
            # pbar.set_postfix(squares=count)
    print(count)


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
