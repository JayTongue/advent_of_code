with open('2026/data/8.txt', 'r') as infile:
    seed, start, length = [i.split(': ')[-1] for i in infile.read().split('\n')]

start, length = int(start)+int(1e14)-1, int(length)
refs = []
for step in range(10):
    refs += [step for _ in range(step)]

def recur_idx(target):
    idx = 0
    n = 1
    while True: # not actually recursion because recusion limit
        idx += n
        if idx > target:
            return n, idx-n
        n += 1
password = []

for i in range(start, start + length):
    index = i

    while index >= len(seed):
        target = index - len(seed)
        n, block_start = recur_idx(target)
        offset = target - block_start
        index = 2 * n - 2 - offset

    password.append(seed[index])

print("".join(password))