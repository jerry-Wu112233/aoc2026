from collections import Counter
from math import prod
from typing import Dict


def parse_input() -> Dict[int, int]:
    occurrences: Dict[int, int] = Counter()
    with open("input.txt") as f:
        for line in f:
            occurrences[int(line)] += 1
    return occurrences


def part_1() -> int:
    occurrences: Dict[int, int] = parse_input()
    return prod((n for n, _ in occurrences.most_common(3)))


def part_2() -> int:
    occurrences: Dict[int, int] = parse_input()
    return prod((n for n, _ in occurrences.most_common()[: -3 - 1 : -1]))
