import networkx as nx

def parse_input() -> nx.Graph:
    grid = nx.Graph()
    with open("day06/input.txt") as f:
        for line in f.readlines():
            origin, destinations = line.strip().split("-")
            destinations = destinations.split(",")
            for dest in destinations:
                grid.add_edge(origin, dest)
    return grid


def part_1() -> nx.nodes:
    grid = parse_input()
    while len(grid) != 1:
        nodes_to_remove = [node for node, deg in grid.degree() if deg <= 3]
        grid.remove_nodes_from(nodes_to_remove)
    return grid.nodes

def part_2() -> int:

    