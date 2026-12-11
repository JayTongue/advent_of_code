with open('2026/data/11.txt', 'r') as infile:
    data = [i[6:] for i in infile.read().split('\n')]

def check_cond(acc, cond):
    if cond[1] == '>':
        return acc > int(cond[2])
    return acc < int(cond[2])
def get_int_pos(ins):
    return 2 - ins.index("acc")
def do_math(acc, ins, int_pos):
    if int_pos == 0:
        if ins[1] == '+':
            return int(ins[int_pos]) + acc
        elif ins[1] == '-':
            return  int(ins[int_pos]) - acc
    elif int_pos == 2:
        if ins[1] == '+':
            return int(ins[int_pos]) + acc
        elif ins[1] == '-':
            return  acc - int(ins[int_pos])

acc = 2026
for d in data:
    if "if" in d:
        ins, cond = [i.split(' ') for i in d.split(' if ')]
        if check_cond(acc, cond):
            int_pos = get_int_pos(ins)
            acc = do_math(acc, ins, int_pos)
    else:
        ins = d.split(' ')
        int_pos = get_int_pos(ins)
        acc = do_math(acc, ins, int_pos)
print(acc)