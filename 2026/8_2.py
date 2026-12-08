from pprint import pprint
with open('2026/data/8.txt', 'r') as infile:
    seed, start, length = [i.split(': ')[-1] for i in infile.read().split('\n')]

start, length = int(start)+int(1e14), int(length)
# refs = [0 for _ in range(len(seed))]
refs = []
for step in range(10):
    refs += [step for _ in range(step)]
# for idx in range(len(refs)):
#     print(idx, refs[idx])

def recur_idx(target):
    idx = 0
    n = 1
    while True: # not actually recursion because recusion limit
        idx += n
        if idx > target:
            return n, idx-n
        n += 1
for i in range(start, start+length):
    print(recur_idx(i))