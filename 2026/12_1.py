from pprint import pprint
from collections import deque, defaultdict
from itertools import permutations
from heapq import heappush, heappop, heapify

with open('2026/data/12.txt', 'r') as infile:
    data = [i.split('\n\n') for i in infile.read().split('\n\n\n')]
room_dict = {}
for name, recur, simp in data:
    room_dict[name[6]] = {'recur': [list(i) for i in recur.split('\n')], 
                          'simp': [list(i) for i in simp.split('\n')]}

# pprint(room_dict)

def get_openings(layout):
    top =  [(0, i) for i in range(len(layout[0])) if layout[0][i] == '.']
    bottom = [(len(layout)-1, i) for i in range(len(layout[-1])) if layout[-1][i] == '.']
    left = [(i, 0) for i in range(len(layout)) if layout[i][0] == '.']
    right = [(i, len(layout)-1) for i in range(len(layout)) if layout[i][-1] == '.']
    openings = top + bottom + left + right
    return openings

def get_dots(layout):
    dots = []
    for row_idx in range(1, len(layout)-1):
        for col_idx in range(1, len(layout[0])-1):
            if layout[row_idx][col_idx] == '.':
                dots.append((row_idx, col_idx))
    return dots


def bfs(openings, dots):
    open_cells = set(openings)
    open_cells.update(dots)
    result = {}

    for start in openings:
        queue = deque([start])
        distances = {start: 0}

        while queue:
            cell = queue.popleft()
            row, col = cell
            neighbors = [
                (row - 1, col),
                (row + 1, col),
                (row, col - 1),
                (row, col + 1),
            ]

            for neighbor in neighbors:
                if neighbor in open_cells and neighbor not in distances:
                    distances[neighbor] = distances[cell] + 1
                    queue.append(neighbor)

        result[start] = {
            end: distances[end]
            for end in openings
            if end != start and end in distances
        }

    return result
        
all_simps = {}
for room_type in room_dict.keys():
    layout = room_dict[room_type]['simp']
    openings = get_openings(layout)
    dots = get_dots(layout)
    bfs_result = bfs(openings, dots)
    all_simps[room_type] = bfs_result

# pprint(all_simps)

def block_neighbors(cursor):
    x, y = cursor 
    return [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]

def make_offset_dict(recur_layout, all_simps, block_dim):
    graph = {}

    for tile_row, tiles in enumerate(recur_layout):
        for tile_col, room_type in enumerate(tiles):
            row_offset = tile_row * block_dim
            col_offset = tile_col * block_dim

            for (row, col), exits in all_simps[room_type].items():
                door = (row + row_offset, col + col_offset)
                graph[door] = {
                    (r + row_offset, c + col_offset): cost
                    for (r, c), cost in exits.items()
                }

    for row, col in graph:
        door = (row, col)
        for neighbor, crosses_seam in (
            ((row + 1, col), (row + 1) % block_dim == 0),
            ((row, col + 1), (col + 1) % block_dim == 0),
        ):
            if crosses_seam and neighbor in graph:
                graph[door][neighbor] = 1
                graph[neighbor][door] = 1

    return graph

def run_dict(graph, width, start=None):
    if start is None:
        starts = [door for door in graph if door[1] == 0]
    else:
        starts = [start]

    best = {door: 0 for door in starts}
    queue = [(0, door) for door in best]
    heapify(queue)

    while queue:
        steps, door = heappop(queue)
        if steps != best[door]:
            continue

        if start is None and door[1] == width - 1:
            return steps

        for next_door, edge_cost in graph[door].items():
            total = steps + edge_cost
            if next_door not in best or total < best[next_door]:
                best[next_door] = total
                heappush(queue, (total, next_door))

    return best if start is not None else None


# for room_type in room_dict.keys():
#     recur_layout = room_dict[room_type]['recur']
#     block_dim = len(room_dict["T"]["simp"])  # 5
#     width = len(recur_layout[0]) * block_dim
#     offset_dict = make_offset_dict(recur_layout, all_simps, block_dim)
#     results = run_dict(offset_dict, width)
#     print(results)

levels = 8
block_dim = len(room_dict["T"]["simp"])

for _ in range(levels):
    next_simps = {}

    for room_type, room in room_dict.items():
        layout = room["recur"]
        graph = make_offset_dict(layout, all_simps, block_dim)
        height = len(layout) * block_dim
        width = len(layout[0]) * block_dim

        doors = {
            (r, c) for r, c in graph
            if r in (0, height - 1) or c in (0, width - 1)
        }

        next_simps[room_type] = {}
        for start in doors:
            distances = run_dict(graph, width, start=start)
            next_simps[room_type][start] = {
                end: steps for end, steps in distances.items()
                if end != start and end in doors
            }

    all_simps = next_simps
    block_dim *= len(room_dict["T"]["recur"])
layout = room_dict["T"]["recur"]
width = len(layout[0]) * block_dim
graph = make_offset_dict(layout, all_simps, block_dim)
answer = run_dict(graph, width)

print(f"T: {levels=} {block_dim=} {width=} {answer=}")