with open('2026/data/4.txt', 'r') as infile:
    barcode = ''.join(infile.read().split('\n'))

for split_len in range(len(barcode)-1, 0, -1):
    first_split = barcode[0:split_len]
    segs = [first_split]
    remaining = barcode[split_len:]
    while True:
        if len(remaining) < split_len:
            if remaining:
                segs.append(remaining + '?'*(split_len-len(remaining)))
            break
        else:
            segs.append(remaining[:split_len])
            remaining = remaining[split_len:]
    good = True
    for idx in range(split_len):
        comparisons = [seg[idx] for seg in segs]
        if (len(set(comparisons)) == 1) or ((len(set(comparisons)) == 2) and ('?' in comparisons)):
            continue
        else:
            good = False
            break
    if good:
        sol = split_len
print(sol)