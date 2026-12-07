#  Task 5.5.2: Normalise an array of 10 random values (make mean=0, std=1). Verify with .mean() and .std(). 

import numpy as np

arr = np.random.random(10)

mean = arr.mean()
std = arr.std()

normalized_arr = (arr - mean) / std

print("Original Array:")
print(arr)

print("\nNormalized Array:")
print(normalized_arr)

print("\nVerification:")
print("Mean:", normalized_arr.mean())
print("Standard Deviation:", normalized_arr.std())