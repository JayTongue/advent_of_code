import os
import sys
from cffi import FFI

script_dir = os.path.dirname(os.path.abspath(__file__)) #pwd
cffi_dir = os.path.join(script_dir, "cffi") #points to cffi folder

sys.path.insert(0, cffi_dir) # adds a path, cffi_dir, at index 0 of paths

c_mod = "_1_1"
ffi = FFI()

ffi.cdef("""
    int counter(const int *values, int val_count);
""")

ffi.set_source(
    c_mod,
    """
    #include <stdint.h>
    #include <stdlib.h>

    static int comp(const void *a, const void *b) {
        int left = *(const int *)a;
        int right = *(const int *)b;
        return (left > right) - (left < right);
    }

    int counter(const int *values, int val_count) {
        int maxi = values[0];
        int mini = values[0];
        for (int i = 0; i < val_count; i++) {
            int v = values[i];
            if (v < mini) {mini = v;}
            if (v > maxi) {maxi = v;} 
        }
        int bucket_len = maxi-mini + 1;
        int *buckets = calloc(bucket_len, sizeof *buckets);

        for (int i = 0; i < val_count; i++) {
            int v = values[i] - mini;
            buckets[v]++;
        }

        int *sorted = malloc(bucket_len * sizeof *sorted);
        for (int i = 0; i<bucket_len; i++) {
            sorted[i] = buckets[i];
        }

        qsort(sorted, bucket_len, sizeof(int), comp);
        int v1 = sorted[bucket_len-1]; 
        int v2 = sorted[bucket_len-2];
        int v3 = sorted[bucket_len-3];
        int sol = 1;
        
        for (int i = 0; i < bucket_len; i++) {
            int val = buckets[i];
            if (val == v1 || val == v2 || val == v3) {
                sol *= i+mini;
            }
        }
        free(buckets);
        return sol;
    }
    """
)

ffi.compile(tmpdir=cffi_dir, verbose=True)

from _1_1 import lib

with open('2026/data/1.txt', 'r') as infile:
    numbers = list(map(int, infile.read().split('\n')))

c_array = ffi.new("int[]", numbers)
sol = lib.counter(c_array, len(numbers))
print(sol)