import networkx as nx
from collections import Counter
import math

with open('2026/data/6.txt', 'r') as infile:
    data = [i.split('-') for i in infile.read().split('\n') if i]
    data = {int(a): [int(c) for c in b.split(',')] for a, b in data}

G = nx.Graph(data)
center = nx.center(G)[0]

def find_corners(edges: dict):
    all_edges = [f for e in edges.keys() for f in G.neighbors(e)]
    return [k for k, v in Counter(all_edges).items() if v == 2]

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
    corners = find_corners(working_neighbors)
    seq = sequence(working_neighbors, corners)
    ring_coords = build_ring_coords(ring_count)
    sequenced = find_alignment(seq, ring_coords, working_neighbors, grid)
    if sequenced:
        grid |= sequenced
    working_ring = seq
    ring_count += 1

waypoints = {1:(11, 20), 2:(10, 22), 3:(12, 20)}
# waypoints = {1:(47, 30), 2:(29, 59), 3:(56, 35)}

