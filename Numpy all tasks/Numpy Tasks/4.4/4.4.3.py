# Task 4.4.3: From the array [34, -5, 12, 0, -8, 99, 47, -1], extract all negative values and replace them with their absolute values in the original array. 

import numpy as np

arr = np.array([34, -5, 12, 0, -8, 99, 47, -1])

negative_values = arr[arr < 0]

arr[arr < 0] = np.abs(arr[arr < 0])

print("Original Negative Values:", negative_values)
print("Updated Array:", arr)