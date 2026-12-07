# Task 5.5.4: Use broadcasting to create the multiplication table for numbers 1–9 as a 9×9 matrix. No loops allowed. 

import numpy as np

arr = np.arange(1, 10)

row = arr.reshape(9, 1)

table = row * arr

print("9×9 Multiplication Table:")
print(table)