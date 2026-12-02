sequence = list('roygbv')

def sort_instruction(instruction):
    def find_dist(start_pos, letter):
        new_pos = sequence.index(letter)
        if start_pos < new_pos:
            return new_pos - start_pos
        elif start_pos == new_pos:
            return len(sequence)
        elif start_pos > new_pos:
            return len(sequence) - start_pos + new_pos

    start_pos = 0 ; new_ins = []
    while len(instruction) > 0:
        distances = [find_dist(start_pos, i) for i in instruction]
        max_dist = max(distances)
        move_idx = distances.index(max_dist)
        new_ins.append(instruction[move_idx]) ; instruction.pop(move_idx)
    return new_ins

with open('2026/data/2.txt', 'r') as infile:
    sorted_instruction = sort_instruction(list(infile.read()))
   
travel = 0 ; last_pos = 0
for ins in sorted_instruction:
    relative_pos = sequence.index(ins)
    if relative_pos > last_pos:
        travel += relative_pos - last_pos
    else:
        travel += len(sequence) - last_pos + relative_pos
    last_pos = relative_pos
print(travel)
