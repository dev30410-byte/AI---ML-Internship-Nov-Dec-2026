# Task 6.3.2: Stack two 3×4 arrays vertically and horizontally. Print the shape of each result. 

import numpy as np

A = np.arange(1, 13).reshape(3, 4)
B = np.arange(13, 25).reshape(3, 4)

vertical_stack = np.vstack((A, B))

horizontal_stack = np.hstack((A, B))

print("Array A:")
print(A)

print("\nArray B:")
print(B)

print("\nVertical Stack:")
print(vertical_stack)
print("Shape:", vertical_stack.shape)

print("\nHorizontal Stack:")
print(horizontal_stack)
print("Shape:", horizontal_stack.shape)