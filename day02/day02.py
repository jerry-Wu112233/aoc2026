from collections import Counter
from itertools import chain

def parse_input() -> str:
    with open("day02/input.txt") as f:
        return f.readline().strip()

INSTRUCTION: str = "roygbv"

def part_1(program: str) -> int:
    dist = 0
    current_pos = 0

    for p in program:
        next_pos = INSTRUCTION.index(p)
        if current_pos >= next_pos:
            dist += len(INSTRUCTION) - abs(current_pos - next_pos)
        else:
            dist += next_pos - current_pos
        current_pos = next_pos
    return dist

def part_2() -> int:
    program = parse_input()
    weighted_chars  = {c : i for i, c in enumerate("rvbgyo")}
    sorted_program = "".join(sorted(program, key=lambda c: weighted_chars.get(c, float('inf'))))
    return part_1(sorted_program)
