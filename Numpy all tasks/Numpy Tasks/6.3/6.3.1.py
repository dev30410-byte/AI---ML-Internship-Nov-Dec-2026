# Task 6.3.1: Create a 1D array of 30 elements and reshape it into (5, 6), (2, 3, 5), and (6, 5). Confirm all have 30 elements.

import numpy as np

arr = np.arange(1, 31)

arr_5x6 = arr.reshape(5, 6)
arr_2x3x5 = arr.reshape(2, 3, 5)
arr_6x5 = arr.reshape(6, 5)

print("Original 1D Array:")
print(arr)

print("\nReshaped Array (5, 6):")
print(arr_5x6)

print("\nReshaped Array (2, 3, 5):")
print(arr_2x3x5)

print("\nReshaped Array (6, 5):")
print(arr_6x5)

print("\nVerification:")
print("(5, 6) Array Size:", arr_5x6.size)
print("(2, 3, 5) Array Size:", arr_2x3x5.size)
print("(6, 5) Array Size:", arr_6x5.size)