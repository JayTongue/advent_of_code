from pprint import pprint
import os
import sys
from cffi import FFI

script_dir = os.path.dirname(os.path.abspath(__file__)) #pwd
cffi_dir = os.path.join(script_dir, "cffi") #points to cffi folder

sys.path.insert(0, cffi_dir) # adds a path, cffi_dir, at index 0 of paths

c_mod = "_3_2"
ffi = FFI()

ffi.cdef("""
    int find_squares(const int *trees, int tree_count, int row_dim, int col_dim);
""")

ffi.set_source(
    c_mod,
    """
    #include <stdio.h>
    #include <stdlib.h>

    int find_squares(const int *trees, int tree_count, int row_dim, int col_dim) {
        int square_count = 0;
        for (int tree = 0; tree < tree_count-1; tree++) {
            for (int mate = tree + 1; mate < tree_count; mate++) {
                int tree_r = trees[tree*2];
                int tree_c = trees[tree*2+1];
                int mate_r = trees[mate*2];
                int mate_c = trees[mate*2+1];

                int rise = abs(tree_r - mate_r);
                int run = abs(tree_c - mate_c);

                int corner3r ; int corner3c;
                int corner4r ; int corner4c; 
                if (tree_c < mate_c) {
                    corner3r = mate_r + run;
                    corner3c = mate_c - rise;
                    corner4r = tree_r + run;
                    corner4c = tree_c - rise;
                } else {
                    corner3r = mate_r + run; 
                    corner3c = mate_c + rise;
                    corner4r = tree_r + run;
                    corner4c = tree_c + rise;
                }

                if (corner3r < tree_r || 
                    corner3r >= row_dim ||
                    corner3c < 0 || 
                    corner3c >= col_dim ||
                    corner4r < tree_r || 
                    corner4r >= row_dim ||
                    corner4c < 0 || 
                    corner4c >= col_dim ) {continue;} //stupid if gate

                int corner3 = 0;
                int corner4 = 0;
                for (int checker_idx = mate+1; checker_idx < tree_count; checker_idx++) {
                    if (trees[checker_idx*2] == corner3r && trees[checker_idx*2+1] == corner3c) {corner3 = 1;}
                    if (trees[checker_idx*2] == corner4r && trees[checker_idx*2+1] == corner4c) {corner4 = 1;}
                }
                if (corner3 == 1 && corner4 == 1) {square_count++;}
                
            }
        }
        return square_count;
    }
    """
)
ffi.compile(tmpdir=cffi_dir, verbose=True)

from _3_2 import lib

with open('2026/data/3.txt', 'r') as infile:
    data = [list(i) for i in infile.read().split('\n')]
    data = [[0 if j == '.' else 1 for j in line] for line in data]
row_dim, col_dim = len(data), len(data[0])

trees = []
for row_idx in range(row_dim):
    for col_idx in range(col_dim):
        if data[row_idx][col_idx] == 1:
            trees.append(row_idx) ; trees.append(col_idx)
# pprint(trees)

c_array = ffi.new("int[]", trees)
sol = lib.find_squares(c_array, len(trees)//2, row_dim, col_dim)
print(sol)