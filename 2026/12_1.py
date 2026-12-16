from pprint import pprint
from collections import deque

with open('2026/data/12.txt', 'r') as infile:
    data = [i.split('\n\n') for i in infile.read().split('\n\n\n')]
room_dict = {}
for name, recur, simp in data:
    room_dict[name[6]] = {'recur': [list(i) for i in recur.split('\n')], 
                          'simp': [list(i) for i in simp.split('\n')]}

# pprint(room_dict)

def make_big_map(room_dict, inmap, mode='simp'):
    outmap = []
    for row in inmap:
        row_maps = [room_dict[submap][mode] for submap in row]
        outmap.append(row_maps)
    big_map = []
    for maprow in outmap:
        for i in range(len(maprow[0])):
            small_row = [submap[i] for submap in maprow]
            big_map.append([j for i in small_row for j in i])
    return big_map

def get_neighbors(big_map, pt):
    x, y = pt
    cartesian = [i for i in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)] 
                    if 0<= i[0] < len(big_map) and 0 <= i[1] < len(big_map[0])]
    return [c for c in cartesian if big_map[c[0]][c[1]] == '.']

def bfs(dq):    
    while True:
        path = dq.popleft()
        if path[-1] in ends:
            return len(path) -1 #remove starting node to just count moves
        neighbors = get_neighbors(big_map, path[-1])
        for neighbor in neighbors:
            if neighbor not in path:
                dq.append(path + [neighbor])
        if len(dq) == 0:
            return False


for room_type in room_dict.keys():
    big_map = make_big_map(room_dict, room_dict[room_type]['recur'], mode='simp')
    print(len(big_map))

# inmap = room_dict['T']['recur']
# for i in range(5):
#     inmap = make_big_map(room_dict, inmap, mode='recur')
#     print(len(inmap))
# big_map = make_big_map(room_dict, inmap, mode='simp')

    starts = [(i, 0) for i in range(len(big_map)) if big_map[i][0] == '.']
    ends = [(i, len(big_map[0])-1) for i in range(len(big_map)) if big_map[i][len(big_map[0])-1] == '.']
    # shortest = [bfs(deque([[start]])) for start in starts if bfs(deque([[start]]))]
    shortest = [bfs(deque([[start]])) for start in starts]

    print(room_type, shortest)
