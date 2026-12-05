from itertools import zip_longest


def parse_input() -> list[str]:
    with open("day04/input.txt") as f:
        return [l.strip() for l in f.readlines()]


def part_1() -> int:
    instructions: list[str] = parse_input()
    return sum(part_2(instr) for instr in instructions)


def part_2(instruction: str) -> int:
    for i in range(1, len(instruction)):
        if check_compatibility(_partition(instruction, i)):
            return i
    return -1


def _partition(instruction: str, partition_size: int) -> list[str]:
    return [instruction[i : i + partition_size] for i in range(0, len(instruction), partition_size)]


def check_compatibility(partitions: list[str]) -> bool:
    for chars in zip_longest(*partitions, fillvalue="?"):
        char_set: set[str] = set(chars)
        if len(char_set) > 2:
            return False
        if len(char_set) == 2 and "?" not in set(chars):
            return False
    return True
