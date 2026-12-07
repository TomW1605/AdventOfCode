import math
import time
from itertools import product, combinations_with_replacement

class Num:
    def __init__(self):
        self.num = 0
        # print(self.num)

    def instruction(self, instruction):
        instruction = instruction.strip('[]')

        pre_num = self.num

        if instruction.startswith("*"):
            self.mult(int(instruction[1:]))
        elif instruction.startswith("/"):
            self.div(int(instruction[1:]))
        elif instruction == "oct":
            self.oct()
        elif instruction == "bksp":
            self.bksp()
        elif "->" in instruction:
            self.replace(instruction[0], instruction[-1])
        else:
            self.add(instruction)

        if len(str(self.num)) > 4:
            self.num = pre_num

    def add(self, num):
        self.num = int(str(self.num) + str(num))
        # print(self.num)

    def mult(self, num):
        self.num = self.num * num
        # print(self.num)

    def div(self, num):
        self.num = math.floor(self.num / num)
        # print(self.num)

    def replace(self, num1, num2):
        self.num = int(str(self.num).replace(num1, num2))
        # print(self.num)

    def oct(self):
        self.num = int(oct(self.num)[2:])
        # print(self.num)

    def bksp(self):
        if len(str(self.num)) == 1:
            self.num = 0
        else:
            self.num = int(str(self.num)[:-1])
        # print(self.num)

def part1(input_lines):
    print(input_lines)
    buttons = input_lines[0].split(" ")
    values = set()
    for combo in product(buttons, repeat=3):
        num = Num()
        for button in combo:
            num.instruction(button)
        values.add(num.num)
        print(f"{num.num}: {combo}")
    print(values)
    print(sum(values))

def part2(input_lines):
    print(input_lines)
    buttons = input_lines[0].split(" ")
    values = set()
    for combo in combinations_with_replacement(buttons):
        num = Num()
        for button in combo:
            num.instruction(button)
        values.add(num.num)
        print(f"{num.num}: {combo}")
    print(values)
    print(sum(values))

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
