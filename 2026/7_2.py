from sympy import Matrix

with open('2026/data/7.txt', 'r') as infile:
    data = [i.split(' ') for i in infile.read().split('\n')]


def get_names(instruction):
    if instruction[2] == 'at':
        return [instruction[0]]
    elif instruction[3] == 'from':
        return [instruction[0], instruction[-1]]
    elif instruction[2] == 'between':
        return [instruction[0], instruction[3], instruction[5]]

names = sorted({name for instruction in data for name in get_names(instruction)})
col = {name: i for i, name in enumerate(names)}

coefficients = []
constants = []

for instruction in data:
    locations = get_names(instruction)
    row = [0] * len(names)

    if len(locations) == 1:
        weights = (1,)
        rhs = tuple(map(int, instruction[3].split(",")))
    elif len(locations) == 2:
        weights = (1, -1)
        rhs = tuple(map(int, instruction[2].split(",")))
    else:
        weights = (2, -1, -1)
        rhs = (0, 0)

    for name, weight in zip(locations, weights):
        row[col[name]] += weight

    coefficients.append(row)
    constants.append(rhs)

solution, _ = Matrix(coefficients).gauss_jordan_solve(Matrix(constants))
bits = str(tuple(solution.row(col['X'])))[1:-1].split(', ')
print(f'{bits[0]},{bits[1]}')