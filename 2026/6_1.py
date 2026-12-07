import networkx as nx

with open('2026/data/6.txt', 'r') as infile:
    data = [i.split('-') for i in infile.read().split('\n') if i]
    data = {int(a): [int(c) for c in b.split(',')] for a, b in data}

G = nx.Graph(data)
print(nx.center(G)[0])