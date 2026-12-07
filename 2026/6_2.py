import networkx as nx
from collections import Counter

with open('2026/data/6.txt', 'r') as infile:
    data = [i.split('-') for i in infile.read().split('\n') if i]
    data = {int(a): [int(c) for c in b.split(',')] for a, b in data}

G = nx.Graph(data)
center = nx.center(G)[0]

def find_corners(edges, grid):
    counts = Counter(n for node in edges for n in G.neighbors(node))
    return [
        n for n, count in counts.items()
        if count == 2 and n not in grid and n not in edges
    ]

def sequence(edges, corners):
    H = G.subgraph(list(edges.keys())+corners)
    return [u for u, _ in nx.find_cycle(H)]

def build_ring_coords(ring_count):
    top = [(i, ring_count) for i in range(-ring_count, ring_count+1)]
    right = [(ring_count, i) for i in range(ring_count-1, -ring_count-1, -1)]
    bottom = [(i, -ring_count) for i in range(ring_count-1, -ring_count, -1)]
    left = [(-ring_count, i) for i in range(-ring_count, ring_count)]
    return top + right + bottom + left

def find_alignment(seq, ring_coords, working_neighbors, grid):
    def get_cartesian(coord):
        return [(coord[0]+1, coord[1]), (coord[0]-1, coord[1]), (coord[0], coord[1]-1), (coord[0], coord[1]+1)]
    for start_pos in range(len(seq)):
        shuffled_seq = seq[start_pos:] + seq[:start_pos]
        match = True
        for node, coord in zip(shuffled_seq, ring_coords):
            node_adj = get_cartesian(coord)
            if node in working_neighbors.keys():
                if grid[working_neighbors[node]] not in node_adj:
                    match = False
                    break
        if match:
            return {k: v for k, v in zip(shuffled_seq, ring_coords)}

grid = {center: (0, 0)}
working_ring = [center]
ring_count = 1

while True:
    if len(grid) == len(data):
        break
    working_neighbors = {n:wr for wr in working_ring for n in G.neighbors(wr) if n not in grid.keys()}
    if not working_neighbors:
        break
    corners = find_corners(working_neighbors, grid)
    seq = sequence(working_neighbors, corners)
    ring_coords = build_ring_coords(ring_count)

    if len(seq) != len(ring_coords):
        raise ValueError(
            f"Ring {ring_count}: found {len(seq)} nodes, expected {len(ring_coords)}"
        )

    sequenced = find_alignment(seq, ring_coords, working_neighbors, grid)

    if sequenced is None:
        sequenced = find_alignment(seq[::-1], ring_coords, working_neighbors, grid)

    if sequenced is None:
        raise ValueError(f"Ring {ring_count}: no alignment in either direction")

    grid.update(sequenced)
    working_ring = seq ; ring_count += 1


def orientations(grid):
    for mirrored in (False, True):
        p = {
            node: (-x if mirrored else x, y)
            for node, (x, y) in grid.items()
        }
        for _ in range(4):
            yield p
            p = {node: (y, -x) for node, (x, y) in p.items()}

waypoints = {1:(47, 30), 2:(29, 59), 3:(56, 35)}

for p in orientations(grid):
    dx = waypoints[1][0] - p[1][0]
    dy = waypoints[1][1] - p[1][1]

    if all(
        (p[node][0] + dx, p[node][1] + dy) == target
        for node, target in waypoints.items()
    ):
        aligned = {node: (x + dx, y + dy) for node, (x, y) in p.items()}
        print(aligned[2026])
        break


