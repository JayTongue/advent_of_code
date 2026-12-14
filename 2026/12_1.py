from pprint import pprint
from collections import deque

with open('2026/data/12.txt', 'r') as infile:
    data = [i.split('\n\n') for i in infile.read().split('\n\n\n')]
room_dict = {}
for name, recur, simp in data:
    room_dict[name[6]] = {'recur': recur.split('\n'), 
                          'simp': simp.split('\n')}

def make_big_map(room_dict, mode='simp'):
    outmap = []
    for row in room_dict['T']['recur']:
        row_maps = [room_dict[submap][mode] for submap in row]
        outmap.append(row_maps)
    big_map = []
    for maprow in outmap:
        for i in range(len(maprow[0])):
            small_row = [submap[i] for submap in maprow]
            big_map.append(list(''.join(small_row)))
    return big_map

big_map = make_big_map(room_dict, mode='recur')
for i in range(2):
    big_map = make_big_map(big_map, mode='simp')

starts = [(i, 0) for i in range(len(big_map)) if big_map[i][0] == '.']
ends = [(i, len(big_map[0])-1) for i in range(len(big_map)) if big_map[i][len(big_map[0])-1] == '.']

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

shortest = [bfs(deque([[start]])) for start in starts if bfs(deque([[start]]))]
pprint(shortest)