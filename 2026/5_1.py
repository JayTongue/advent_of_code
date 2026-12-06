from itertools import product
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

sol = set()
for rep in range(1, 4):
    for perm in product(buttons, repeat=rep):
        val = 0
        for p in perm:
            val = press_button(val, p)
        sol.add(val)
print(sum(sol))
