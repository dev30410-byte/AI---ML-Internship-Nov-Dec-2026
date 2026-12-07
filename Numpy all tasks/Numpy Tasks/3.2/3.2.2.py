# Task 3.2.2: Create an int64 array and convert it to float32. Compare nbytes before and after. 

import numpy as np

arr_int = np.array([10, 20, 30, 40, 50], dtype=np.int64)

memory_before = arr_int.nbytes

arr_float = arr_int.astype(np.float32)

memory_after = arr_float.nbytes

print("Original Array:", arr_int)
print("Original Data Type:", arr_int.dtype)
print("Memory Before Conversion:", memory_before, "bytes")

print("\nConverted Array:", arr_float)
print("Converted Data Type:", arr_float.dtype)
print("Memory After Conversion:", memory_after, "bytes")

print("\nMemory Saved:", memory_before - memory_after, "bytes")