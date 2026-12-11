import time

def define_missing(point, instructions):
    for ref_point, instruction in instructions.items():
        if point in instruction:
            if "between" in instruction:
                mid_point = ref_point
                outer_point1, outer_point2 = instruction.split(" ")[2::2]
                other_point = outer_point1 if outer_point1 != point else outer_point2
                instructions[point] = f"{mid_point}-{other_point}"
                return instructions
    return instructions

def handle_instruction(point, instructions: dict[str, str], last_instructions = []) -> tuple[int, int]:
    point_instructions = [instruction.split(" ") for instruction in instructions if point in instruction.split(" ")]
    point_instructions.sort(key=lambda x: x.index(point))
    for instruction in point_instructions:
        print(instruction)
        last_instructions.append(instruction)
        try:
            if "from" in instruction:
                ref_point = instruction[-1]
                ref_x, ref_y = handle_instruction(ref_point, instructions, last_instructions)
                move_x, move_y = instruction[2].split(",")
                end_x, end_y = ref_x, ref_y
                if move_x[0] == "-":
                    end_x = ref_x - int(move_x[1:])
                elif move_x[0] == "+":
                    end_x = ref_x + int(move_x[1:])
                if move_y[0] == "-":
                    end_y = ref_y - int(move_y[1:])
                elif move_y[0] == "+":
                    end_y = ref_y + int(move_y[1:])
                return end_x, end_y
            elif "between" in instruction:
                if instruction[0] == point:
                    point1, point2 = instruction[3::2]
                    x1, y1 = handle_instruction(point1, instructions, last_instructions)
                    x2, y2 = handle_instruction(point2, instructions, last_instructions)
                    return ((x1 + x2) // 2, (y1 + y2) // 2)
                elif instruction[3] == point:
                    mid_x, mid_y = handle_instruction(instruction[0], instructions, last_instructions)
                    other_x, other_y = handle_instruction(instruction[-1], instructions, last_instructions)
                    return 2*mid_x-other_x, 2*mid_y-other_y
                elif instruction[-1] == point:
                    mid_x, mid_y = handle_instruction(instruction[0], instructions, last_instructions)
                    other_x, other_y = handle_instruction(instruction[3], instructions, last_instructions)
                    return 2*mid_x-other_x, 2*mid_y-other_y
            else:
                x, y = instruction[-1].split(",")
                return int(x), int(y)
        except RecursionError:
            continue
        except IndexError:
            continue
        except TypeError:
            continue


def part1(input_lines):
    print(input_lines)
    instructions = {line.split(" ", 1)[0]: line.split(" ", 1)[1] for line in input_lines}
    print(handle_instruction("SHOVEL", input_lines))

def part2(input_lines):
    print(input_lines)
    instructions = {line.split(" ", 1)[0]: line.split(" ", 1)[1] for line in input_lines}
    print(handle_instruction("X", input_lines))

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
