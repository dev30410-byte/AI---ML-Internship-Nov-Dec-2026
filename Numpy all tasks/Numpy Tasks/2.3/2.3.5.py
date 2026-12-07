#  Task 2.3.5: Build a 5×5 checkerboard pattern (alternating 0s and 1s) using slicing and zeros. 

import numpy as np

arr = np.zeros((5, 5), dtype=int)

arr[1::2, ::2] = 1
arr[::2, 1::2] = 1

print("5×5 Checkerboard Pattern:")
print(arr)