# Task 3.2.1: Create a (4, 3, 2) array of ones. Print its ndim, shape, size, and total memory in bytes. 

import numpy as np

arr = np.ones((4, 3, 2))

print("3D Array:")
print(arr)

print("\nNumber of Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Total Elements:", arr.size)
print("Total Memory (Bytes):", arr.nbytes)