# Task 4.4.1: Given arr = np.arange(1, 26).reshape(5, 5), extract the 3×3 sub-matrix from the centre.

import numpy as np

arr = np.arange(1, 26).reshape(5, 5)

sub_matrix = arr[1:4, 1:4]

print("Original 5×5 Array:")
print(arr)

print("\nCentral 3×3 Sub-Matrix:")
print(sub_matrix)