with open('2026/data/8.txt', 'r') as infile:
    seed, start, length = [i.split(': ')[-1] for i in infile.read().split('\n')]

start, length = int(start), int(length)
n = 1
def step(seed, n):
    return seed + seed[n-1:n+n-1][::-1]

while True:
    if len(seed) > start + length:
        break
    seed = step(seed, n)
    n += 1

print(seed[start-1:start+length-1])