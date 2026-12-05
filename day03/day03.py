import math
from typing import Dict


Coord = tuple[int, int]
Square = tuple[Coord, Coord, Coord, Coord]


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
    width: int = 0
    length: int = 0
    grid: Dict[Coord, str] = {}
    grid, length, width = parse_input()

    found_squares: set[Square] = set()

    for i in range(length):
        for j in range(width):
            for side_length in range(1, int(math.sqrt(length**2 + width**2))):
                for square_candidate in _generate_all_squares((i, j), side_length):
                    if square_candidate in found_squares:
                        continue
                    if _is_square(square_candidate, grid):
                        found_squares.add(square_candidate)
    return len(found_squares)


def _generate_all_squares(top_left: Coord, side_length: int) -> set[Square]:
    squares: set[Square] = set()
    side_length_squared = side_length**2

    for dx in range(side_length + 1):
        dy_squared = side_length_squared - dx**2
        dy = math.isqrt(dy_squared)
        if dy**2 != dy_squared:
            continue

        for vector_dx, vector_dy in ((dx, dy), (-dx, dy), (dx, -dy), (-dx, -dy)):
            for perpendicular_dx, perpendicular_dy in ((-vector_dy, vector_dx), (vector_dy, -vector_dx)):
                p1 = top_left
                p2 = (top_left[0] + vector_dx, top_left[1] + vector_dy)
                p3 = (top_left[0] + vector_dx + perpendicular_dx, top_left[1] + vector_dy + perpendicular_dy)
                p4 = (top_left[0] + perpendicular_dx, top_left[1] + perpendicular_dy)
                sorted_points = tuple(sorted((p1, p2, p3, p4)))
                square = (sorted_points[0], sorted_points[1], sorted_points[2], sorted_points[3])
                squares.add(square)

    return squares


def _is_square(coords: Square, grid: Dict[Coord, str]) -> bool:
    return all(coord in grid and grid[coord] == "#" for coord in coords)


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
