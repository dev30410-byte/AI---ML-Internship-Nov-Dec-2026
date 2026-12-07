# Task 6.3.3: Create a column vector from [10, 20, 30, 40] using np.newaxis. Add it to a 4×3 matrix using broadcasting. 

import numpy as np

arr = np.array([10, 20, 30, 40])

column_vector = arr[:, np.newaxis]

matrix = np.arange(1, 13).reshape(4, 3)

result = matrix + column_vector

print("Original Array:")
print(arr)

print("\nColumn Vector:")
print(column_vector)

print("\nOriginal 4×3 Matrix:")
print(matrix)

print("\nResult After Broadcasting:")
print(result)

print("\nShapes:")
print("Column Vector Shape:", column_vector.shape)
print("Matrix Shape:", matrix.shape)
print("Result Shape:", result.shape)