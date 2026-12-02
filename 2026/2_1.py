sequence = list('roygbv')

with open('2026/data/2.txt', 'r') as infile:
    instruction = infile.read()

travel = 0
last_pos = 0
for ins in list(instruction):
    relative_pos = sequence.index(ins)
    if relative_pos > last_pos:
        travel += relative_pos - last_pos
    else:
        travel += len(sequence) - last_pos + relative_pos
    last_pos = relative_pos
print(travel)
