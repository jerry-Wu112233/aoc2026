from enum import Enum
from functools import reduce
from itertools import chain, product


def parse_input() -> list[str]:
    with open("day05/input.txt") as f:
        return f.readline().strip().split(" ")


def part_1() -> int:
    unique_outputs: set[int] = set()

    command_product = list(chain.from_iterable(product(parse_input(), repeat=r) for r in range(1, 4)))

    for commands in command_product:
        unique_outputs.add(reduce(compute_next_state, commands, "0"))
    return sum(int(res) for res in unique_outputs)

def part_2() -> int:
    unique_outputs: set[int] = set()

    stack = ["0"]
    while stack:
        candidate = stack.pop()
        if len(candidate) > 4:
            continue
        if candidate in unique_outputs:
            continue
        
        unique_outputs.add(candidate)
        for command in parse_input():
            stack.append(compute_next_state(candidate, command))
    return sum(int(res) for res in unique_outputs)



def compute_next_state(current_str: str, command_str: str) -> str:
    actual_command = command_str[1:-1]
    match actual_command:
        case "oct":
            return convert_to_oct(current_str)
        case "bksp":
            return delete_rightmost(current_str)
        case _ if "->" in actual_command:
            a, b = actual_command.split("->")
            return transform(current_str, a, b)
        case _ if actual_command.startswith("*"):
            return multiply(current_str, actual_command[1:])
        case _ if actual_command.startswith("/"):
            return divide(current_str, actual_command[1:])
        case _:
            return append(current_str, actual_command)


def transform(original_str: str, original_char: str, new_char: str) -> str:
    return original_str.replace(original_char, new_char)


def append(original: str, char_to_append: str) -> str:
    if original == "0":
        return char_to_append
    return original + char_to_append


def multiply(original: str, multiplicator: str) -> str:
    return str(int(original) * int(multiplicator))


def divide(original: str, divisor: str) -> str:
    assert divisor != "0"
    return str(int(original) // int(divisor))


def convert_to_oct(original: str) -> str:
    return format(int(original), "o")


def delete_rightmost(original: str) -> str:
    if len(original) == 1:
        return "0"
    return original[:-1]


