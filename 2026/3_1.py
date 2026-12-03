import os
import sys
from cffi import FFI

script_dir = os.path.dirname(os.path.abspath(__file__)) #pwd
cffi_dir = os.path.join(script_dir, "cffi") #points to cffi folder

sys.path.insert(0, cffi_dir) # adds a path, cffi_dir, at index 0 of paths

c_mod = "_3_1"
ffi = FFI()

ffi.cdef("""
    int find_squares(const int *data, int row_dim, int col_dim);
""")

ffi.set_source(
    c_mod,
    """
    int val_getter(const int *data, int row_dim, int row_idx, int col_idx) {
        return data[row_idx * row_dim + col_idx];
    }

    int find_squares(const int *data, int row_dim, int col_dim) {
        int square_count = 0;
        for (int row_idx = 0; row_idx < row_dim; row_idx++) {
            for (int col_idx = 0; col_idx < col_dim; col_idx++) {
                int max_dim;
                if ((row_dim - row_idx) > (col_dim - col_idx)) {
                    max_dim = col_dim - col_idx;
                } else {
                    max_dim = row_dim - row_idx;
                }
                for (int check_dim = 1; check_dim < max_dim; check_dim++) {
                    int up_left = val_getter(data, row_dim, row_idx, col_idx);
                    int up_rght = val_getter(data, row_dim, row_idx, col_idx+check_dim);
                    int dn_left = val_getter(data, row_dim, row_idx+check_dim, col_idx);
                    int dn_rght = val_getter(data, row_dim, row_idx+check_dim, col_idx+check_dim);
                    if (up_left == 1 && 
                        up_rght == 1 && 
                        dn_left == 1 && 
                        dn_rght == 1) {
                        square_count++;
                    }
                }
            }
        }
        return square_count;
    }
    """
)
ffi.compile(tmpdir=cffi_dir, verbose=True)

from _3_1 import lib

with open('2026/data/3.txt', 'r') as infile:
    data = [list(i) for i in infile.read().split('\n')]
    data = [[0 if j == '.' else 1 for j in line] for line in data]
row_dim, col_dim = len(data), len(data[0])

data = [j for i in data for j in i]

c_array = ffi.new("int[]", data)
sol = lib.find_squares(c_array, row_dim, col_dim)
print(sol)