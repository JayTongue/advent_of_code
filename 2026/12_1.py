from pprint import pprint
from collections import deque, defaultdict
from itertools import permutations
from heapq import heappush, heappop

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

def bfs(layout, openings, dots):
    x_max = len(layout) ; y_max = len(layout[0])

    def get_neighbors(x, y, x_max, y_max, dots, openings):
        carts = [(r, c) for r, c in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)] if 0 <= r <= x_max and 0 <= c <= y_max]
        return [c for c in carts if any([c in dots, c in openings])]

    bfs_result = {}
    for opening in openings:
        dq = deque([[opening]])
        while True:
            if len(dq) == 0:
                break
            path = dq.popleft()
            x, y = path[-1]
            neighbors = get_neighbors(x, y, x_max, y_max, dots, openings)
            for neighbor in neighbors:
                if neighbor in openings and neighbor != opening:
                    bfs_result[opening] = {neighbor: len(path)}
                    break
                elif neighbor not in path:
                    dq.append(path+[neighbor])
    print(bfs_result)
    return bfs_result
        
all_simps = {}
for room_type in room_dict.keys():
    layout = room_dict[room_type]['simp']
    openings = get_openings(layout)
    dots = get_dots(layout)
    bfs_result = bfs(layout, openings, dots)
    all_simps[room_type] = bfs_result

pprint(all_simps)

def block_neighbors(cursor):
    x, y = cursor 
    return [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]

def block_bits(recur_layout, all_simps):
    block_dim = 5
    offset_dict = defaultdict(list)
    for row_idx in range(len(recur_layout)):
        row_offset = block_dim * row_idx
        for col_idx in range(len(recur_layout[0])):
            col_offset = block_dim * col_idx
            symb_dict = all_simps[recur_layout[row_idx][col_idx]]
            for k, v in symb_dict.items():
                print(k, v)
                offset_k = (k[0]+row_offset, k[1]+col_offset)
                offset_v = {(vk[0]+row_offset, vk[1]+col_offset): vv for vk, vv in v.items()}
                offset_dict[offset_k].append(offset_v)
    pprint(offset_dict)
    # return recur_dists

for room_type in room_dict.keys():
    recur_layout = room_dict[room_type]['recur']
    recur_dists = block_bits(recur_layout, all_simps)
    # print(recur_dists)

    