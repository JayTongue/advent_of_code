from itertools import product

with open('2026/data/4.txt', 'r') as infile:
    barcodes = list(map(list, infile.read().split('\n')))

sol = 0
colorspace = set(list('roygbv'))

for barcode in barcodes:
    instruction_len = 1
    matched = False
    primals = set()
    while not matched:
        memo = {prim * (instruction_len // len(prim))
                for prim in primals
                if instruction_len % len(prim) == 0
                }
        for perm in product(colorspace, repeat=instruction_len):
            if perm not in memo:
                primals.add(perm)
                if all(ch == "?" or ch == perm[idx % instruction_len] for idx, ch in enumerate(barcode)):
                    matched = True
                    break
        if not matched:        
            instruction_len += 1
    sol += instruction_len
print(sol)