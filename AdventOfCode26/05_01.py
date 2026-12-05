import re

input = "[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"
test_input="[9] [*9] [/2] [1->9] [oct] [bksp]"

def single_number(input, instructions_number):
    if input == 0:
        return instructions_number
    else:
        return int(str(input) + str(instructions_number))

def multiply(input, instructions_number):
    return input * instructions_number

def divide(input, instructions_number):
    return int(input / instructions_number)

def replace(input, replacement, replaced_number):
    digits = [int(c) for c in str(input)]
    digits = [replacement if c == replaced_number else c for c in digits]
    return int("".join(map(str, digits)))

def bksp(input):
    if input < 10:
        return 0
    else:
        digits = [int(c) for c in str(input)]
        digits.pop(len(digits) - 1)
        return int("".join(map(str, digits)))

def octal(input):
    octal = oct(input)
    digits = [c for c in str(octal)]
    digits.pop(0)
    digits.pop(0)
    return int("".join(map(str, digits)))

def identify_instruction(instruction, input):
    if re.fullmatch(r"\d", instruction):
        return single_number(input, instruction )
    elif re.fullmatch(r"\*\d", instruction):
        digit = int(instruction[1:])
        return multiply(input, digit)
    elif re.fullmatch(r"/\d", instruction):
        digit = int(instruction[1:])
        return divide(input, digit)
    elif re.fullmatch(r"\d->\d", instruction):
        m = re.fullmatch(r"(\d)->(\d)", instruction)
        old, new = int(m.group(1)), int(m.group(2))
        return replace(input, new, old)
    elif re.fullmatch(r"oct", instruction):
        return octal(input)
    elif re.fullmatch(r"bksp", instruction):
        return bksp(input)
    else:
        print(instruction)
        return (print("unknown instruction"))

def first_star(instructions):
    possible_settings=[0]

    instructions = [p.strip("[]") for p in instructions.split()]
    for instruction in instructions:
        input = 0
        first_input = int(identify_instruction(instruction, input))
        if first_input not in possible_settings:
            possible_settings.append(first_input)
        for instruction in instructions:
            input = first_input
            second_input = int(identify_instruction(instruction, input))
            if second_input not in possible_settings:
                possible_settings.append(second_input)
            for instruction in instructions:
                input = second_input
                third_input = int(identify_instruction(instruction, input))
                if third_input not in possible_settings:
                    possible_settings.append(third_input)
    return possible_settings

"""def second_star(instructions):
    instructions = [p.strip("[]") for p in instructions.split()]
    possible_settings = combinations(instructions, [0], 0)
    return possible_settings

def combinations(instructions, possible_settings, input):
    for instruction in instructions:
        output = int(identify_instruction(instruction, input))
        if output not in possible_settings and output <10000:
            possible_settings.append(output)
        if 0 < output <10000:
            print(output)
            possible_settings = combinations(instructions, possible_settings, output)
    return possible_settings
"""
from collections import deque
def reachable(start, instructions):
    instructions = [p.strip("[]") for p in instructions.split()]
    visited = {start}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for instr in instructions:
            new = int(identify_instruction(instr, state))
            if new is None or not new < 10000:
                continue
            if new not in visited:
                visited.add(new)
                queue.append(new)
    return visited

print(sum(reachable(0, input)))
