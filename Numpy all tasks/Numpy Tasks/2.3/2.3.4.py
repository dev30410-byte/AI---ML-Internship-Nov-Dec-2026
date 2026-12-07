#  Task 2.3.4: Create a 3×3 random integer array with values between 10 and 99. Find its minimum and maximum values. 

import numpy as np

arr = np.random.randint(10, 100, size=(3, 3))

minimum = np.min(arr)
maximum = np.max(arr)

print("Random Array:")
print(arr)

print("\nMinimum Value:", minimum)
print("Maximum Value:", maximum)