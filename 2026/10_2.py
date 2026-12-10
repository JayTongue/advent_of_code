from pprint import pprint
from collections import deque
with open('2026/data/10.txt', 'r') as infile:
    regions = [[list(j) for j in i.split('\n')] for i in infile.read().split('\n\n')]

def build_region_dict(region):
    row_max_idx = len(region)-1 ; col_max_idx = len(region[0])-1
    region_dict = {k:set() for k in ['.', '@', '#', 'S']}
    for row_idx in range(row_max_idx + 1):
        for col_idx in range(col_max_idx + 1):
            region_dict[region[row_idx][col_idx]].add((row_idx, col_idx))
    return region_dict

def next_possibles(region_dict, branch):
    bot_x, bot_y = branch[-1][0], branch[-1][1]
    possibles = [(bot_x+1, bot_y), 
                 (bot_x-1, bot_y), 
                 (bot_x, bot_y+1), 
                 (bot_x, bot_y-1)]
    possibles = [p for p in possibles if (p[0], p[1]) in region_dict['.'] | region_dict['S']]
    return [p for p in possibles if p not in branch]

sol = 1
for region in regions:
    region_dict = build_region_dict(region)
    region_total = 0
    for start_x, start_y in region_dict['@']:
        dq = deque([[(start_x, start_y)]])
        while True:
            branch = dq.popleft()
            pprint(branch)
            if (branch[-1][0], branch[-1][1]) in region_dict['S']:
                region_total += len(branch)-1 #remove starting position
                break
            for possible in next_possibles(region_dict, branch):
                # print(branch, possible)
                dq.append(branch + [possible])
    sol *= region_total
    # print(region_total)
print(sol)
