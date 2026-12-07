# Task 3.2.3: Write a function describe(arr) that prints all six attributes of any given array. 

import numpy as np

def describe(arr):
    print("Array:", arr)
    print("\nArray Properties:")
    print("1. Number of Dimensions (ndim):", arr.ndim)
    print("2. Shape:", arr.shape)
    print("3. Total Elements (size):", arr.size)
    print("4. Data Type (dtype):", arr.dtype)
    print("5. Memory per Element (itemsize):", arr.itemsize, "bytes")
    print("6. Total Memory (nbytes):", arr.nbytes, "bytes")


my_array = np.array([[10, 20, 30], [40, 50, 60]], dtype=np.int32)

describe(my_array)