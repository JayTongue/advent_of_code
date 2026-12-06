from itertools import product
from collections import deque
import math

with open('2026/data/5.txt', 'r') as infile:
    buttons = [i[1:-1] for i in infile.read().split(' ')]

def press_button(val, button):
    if button.isdigit():
        button = int(button)
        if val == 0:
            return button
        else:
            return button + (val * 10 ** (math.floor(math.log(button, 10))+1))
    elif button[0] == '*':
        return val * int(button[1:])
    elif button[0] == '/':
        return val // int(button[1:])
    elif '->' in button:
        a, b = button.split('->')
        return int(str(val).replace(a, b))
    elif button =='oct':
        return int(str((oct(val)))[2:])
    elif button == 'bksp':
        return val//10

dq = deque([[]]) ; seen = {0}

while True:
    if len(dq) == 0:
        break
    else:
        path = dq.popleft()
        for butt in buttons:
            new_path = path + [butt]
            val = 0
            for instr in new_path:
                val = press_button(val, instr)
            if val < 10000 and val not in seen:
                seen.add(val)
                dq.append(new_path)
print(sum(seen))