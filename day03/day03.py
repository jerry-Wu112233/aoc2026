from itertools import combinations
import math
from typing import Dict, NamedTuple


class Coord(NamedTuple):
    x: int
    y: int


class Square(NamedTuple):
    p1: Coord
    p2: Coord
    p3: Coord
    p4: Coord

    def normalized(self) -> "Square":
        return Square(*sorted(self))


def parse_input() -> tuple[Dict[Coord, str], int, int]:
    grid: Dict[Coord, str] = {}
    width: int = 0
    length: int = 0
    with open("day03/input.txt") as f:
        for i, line in enumerate(f.readlines()):
            length = max(length, i)
            for j, ch in enumerate(line.strip()):
                width = max(width, j)
                grid[(i, j)] = ch
    return grid, length + 1, width + 1


def part_1() -> int:
    width: int = 0
    length: int = 0
    grid: Dict[Coord, str] = {}
    grid, length, width = parse_input()

    count: int = 0
    for i in range(length):
        for j in range(width):
            for square_size in range(1, max(length, width)):
                count += _is_axis_aligned_square((i, j), (i + square_size, j + square_size), grid)
    return count


def part_2() -> int:
    grid, _, _ = parse_input()
    hits = {c for c, ch in grid.items() if ch == "#"}

    count = 0
    for (pr, pc), (qr, qc) in combinations(hits, 2):
        dr, dc = qr - pr, qc - pc
        for sr, sc in ((-dc, dr), (dc, -dr)):
            if (pr + sr, pc + sc) in hits and (qr + sr, qc + sc) in hits:
                count += 1
    return count // 4


def _is_axis_aligned_square(top_left_coord: Coord, bot_right_coord: Coord, grid: Dict[Coord, str]) -> bool:
    if top_left_coord not in grid or bot_right_coord not in grid:
        return False
    if grid[top_left_coord] != "#":
        return False
    return (
        grid[top_left_coord]
        == grid[bot_right_coord]
        == grid[(top_left_coord[0], bot_right_coord[1])]
        == grid[(bot_right_coord[0], top_left_coord[1])]
    )


print(part_2())
