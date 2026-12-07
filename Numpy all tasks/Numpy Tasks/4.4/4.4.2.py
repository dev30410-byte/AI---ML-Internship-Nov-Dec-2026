#  Task 4.4.2: Reverse every row of a 4×4 random integer matrix using slicing. 

import numpy as np

arr = np.random.randint(10, 100, size=(4, 4))

reversed_arr = arr[:, ::-1]

print("Original 4×4 Matrix:")
print(arr)

print("\nMatrix After Reversing Every Row:")
print(reversed_arr)