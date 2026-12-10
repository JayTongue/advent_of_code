from pprint import pprint
import copy

# puz = '''...#..
# ......
# F...F.
# L..7..
# ......
# ...#..'''.split('\n')

with open('2026/data/9.txt', 'r') as infile:
    puz = infile.read().split('\n')
puz = [list(i) for i in puz]
# pprint(puz)
row_max = len(puz)-1 ; col_max = len(puz[0])-1

def get_neighbor_coords(row_idx, col_idx):
    #up, right, down, left
    neighbors = [(row_idx-1, col_idx), 
                 (row_idx, col_idx+1), 
                 (row_idx+1, col_idx), 
                 (row_idx, col_idx-1)]
    cleaned = []
    for r, c in neighbors:
        if not all([0 <= r <= row_max, 0 <= c <= col_max]):
            cleaned.append(False)
        else:
            cleaned.append((r, c))
    return cleaned

def get_location(coord):
    if not coord:
        return False
    elif puz[coord[0]][coord[1]] == '#':
        return False
    return puz[coord[0]][coord[1]]

opens = {(True, True, False, False): 'L',
         (True, False, True, False): '|',
         (True, False, False, True): 'J',
         (False, True, True, False): 'F',
         (False, True, False, True): '-',
         (False, False, True, True): '7'}
closes = {(True, True, False, False): '7',
         (True, False, True, False): '-',
         (True, False, False, True): 'F',
         (False, True, True, False): 'J',
         (False, True, False, True): '|',
         (False, False, True, True): 'L'}

up_open = ['F', '7', '|']
down_open = ['J', 'L', '|']
right_open = ['J', '7', '-']
left_open = ['F', 'L', '-']

up_closed = ['L', 'J', '-', False]
down_closed = ['F', '7', '-', False]
left_closed = ['J', '7', '|', False]
right_closed = ['F', 'L', '|', False]

while True:
    new_puz = copy.deepcopy(puz)
    for row_idx in range(row_max+1):
        for col_idx in range(col_max+1):
            if puz[row_idx][col_idx] == '.':
                neighbor_coords = get_neighbor_coords(row_idx, col_idx)
                locs = [get_location(i) for i in neighbor_coords]
                # print((row_idx, col_idx), neighbor_coords, locs)
                pos_open = [i in j for i, j in zip(locs, [up_open, right_open, down_open, left_open])]
                for k, v in opens.items():
                    if pos_open == list(k):
                        new_puz[row_idx][col_idx] = v
                        print('fill open', pos_open)
                        # pprint(new_puz)
                pos_close = [i in j for i, j in zip(locs, [up_closed, right_closed, down_closed, left_closed])]
                for k, v in closes.items():
                    if pos_close == list(k):
                        new_puz[row_idx][col_idx] = v
                        # print('fill closed', pos_close)
                        # pprint(new_puz)
                # print('------------')
    if puz == new_puz:
        break
    else:
        puz = new_puz
# pprint(new_puz)
score = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
sol = 0
for row_idx in range(row_max+1):
    for col_idx in range(col_max+1):
        factor = sum([1, row_idx, col_idx*1000])
        sol += factor * score[new_puz[row_idx][col_idx]]
print(sol)