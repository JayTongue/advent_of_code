from pprint import pprint

with open('2026/data/7.txt', 'r') as infile:
    data = [i.split(' ') for i in infile.read().split('\n')]

coords = {}
while True:
    start_len = len(data)
    for instruction in data:
        node = instruction[0]
        if instruction[2] == 'at':
            pt = [int(i) for i in instruction[-1].split(',')]
            coords[node] = tuple(pt)
            data.remove(instruction)
        elif instruction[3] == 'from':
            comp = instruction[-1]
            if comp in coords.keys():
                pt = [int(i) for i in instruction[2].split(',')]
                coords[node] = (coords[instruction[-1]][0] + pt[0], 
                                coords[instruction[-1]][1] + pt[1])
                data.remove(instruction)
        elif instruction[2] == 'between':
            comp1 = instruction[3] ; comp2 = instruction[5]
            if comp1 in coords.keys() and comp2 in coords.keys():
                coords[node] = ((coords[comp1][0] + coords[comp2][0])//2, 
                                (coords[comp1][1] + coords[comp2][1])//2)
                data.remove(instruction)
        else:
            print('bad instruction', instruction)
    if len(data) == start_len:
        break
print(f'{coords['SHOVEL'][0]},{coords['SHOVEL'][1]}')