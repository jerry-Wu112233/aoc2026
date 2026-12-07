from collections import defaultdict, deque
import re

from dataclasses import dataclass
from typing import Dict


@dataclass
class Coord:
    name: str
    coord_x: int
    coord_y: int


@dataclass
class Between:
    interest: str
    between_first: Coord
    between_second: Coord


@dataclass
class From:
    interest: Coord
    reference: Coord
    dist_x: int
    dist_y: int


def parse_input() -> list[Coord | Between | From]:
    instructions: list[Coord | Between | From] = []
    with open("day07/input.txt") as f:
        for line in f.readlines():
            coord_name: str = line[0]
            line = line.strip()
            match line:
                case _ if " is at " in line:
                    coord_name = line.split(" ")[0]
                    coord_x, coord_y = map(int, line.split(" ")[-1].split(","))
                    instructions.append(Coord(coord_name, coord_x, coord_y))
                case _ if "from" in line:
                    reference: str = line.split(" ")[-1]
                    interest: str = line.split(" ")[0]
                    matches = re.findall(r"[+-]?\d+", line)
                    dist_x, dist_y = map(int, matches)
                    instructions.append(From(interest, reference, dist_x, dist_y))
                case _:
                    match = re.match(r"(.+?) is between (.+?) and (.+)", line)
                    interest, first, second = match.groups()
                    instructions.append(Between(interest, first, second))
    return instructions


def part_1() -> Coord:
    TARGET: str = "SHOVEL"
    return _process_coords()[TARGET]


def part_2() -> None:
    TARGET: str = "X"  # such a troll
    return _process_coords()[TARGET]


def _process_coords() -> Dict[str, Coord]:
    known: Dict[str, Coord] = {}
    clues_by_name: Dict[str, list[From | Between]] = defaultdict(list)

    for clue in parse_input():
        if isinstance(clue, Coord):
            known[clue.name] = clue
        elif isinstance(clue, From):
            clues_by_name[clue.interest].append(clue)
            clues_by_name[clue.reference].append(clue)
        else:
            for name in (clue.interest, clue.between_first, clue.between_second):
                clues_by_name[name].append(clue)

    def infer(clue: From | Between) -> Coord | None:
        if isinstance(clue, From):
            i, r = known.get(clue.interest), known.get(clue.reference)
            if r and not i:
                return Coord(clue.interest, r.coord_x + clue.dist_x, r.coord_y + clue.dist_y)
            if i and not r:
                return Coord(clue.reference, i.coord_x - clue.dist_x, i.coord_y - clue.dist_y)
            return None
        m = known.get(clue.interest)
        a, b = known.get(clue.between_first), known.get(clue.between_second)
        if a and b and not m:
            return Coord(clue.interest, (a.coord_x + b.coord_x) / 2, (a.coord_y + b.coord_y) / 2)
        if m and a and not b:
            return Coord(clue.between_second, 2 * m.coord_x - a.coord_x, 2 * m.coord_y - a.coord_y)
        if m and b and not a:
            return Coord(clue.between_first, 2 * m.coord_x - b.coord_x, 2 * m.coord_y - b.coord_y)
        return None

    queue = deque(known)
    while queue:
        name = queue.popleft()
        for clue in clues_by_name[name]:
            new = infer(clue)
            if new:
                known[new.name] = new
                queue.append(new.name)
    return known
