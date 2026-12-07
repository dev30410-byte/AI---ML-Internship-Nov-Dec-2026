#  Task 5.5.3: Given a 4×5 matrix of random integers 1–50, find: overall sum, row-wise max, columnwise mean, and the index of the global minimum.

import numpy as np

arr = np.random.randint(1, 51, size=(4, 5))

total_sum = np.sum(arr)

row_max = np.max(arr, axis=1)

column_mean = np.mean(arr, axis=0)

min_index = np.unravel_index(np.argmin(arr), arr.shape)

print("Original Matrix:")
print(arr)

print("\nOverall Sum:", total_sum)
print("Row-wise Maximum:", row_max)
print("Column-wise Mean:", column_mean)
print("Global Minimum Index:", min_index)
print("Global Minimum Value:", arr[min_index])