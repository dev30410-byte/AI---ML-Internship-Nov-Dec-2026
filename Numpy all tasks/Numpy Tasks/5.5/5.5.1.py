# Task 5.5.1: Create two 3×3 random arrays A and B. Compute element-wise product, division, and A raised to power B. 

import numpy as np

A = np.random.randint(1, 6, size=(3, 3))
B = np.random.randint(1, 6, size=(3, 3))

product = A * B

division = A / B

power = A ** B

print("Array A:")
print(A)

print("\nArray B:")
print(B)

print("\nElement-wise Product (A * B):")
print(product)

print("\nElement-wise Division (A / B):")
print(division)

print("\nElement-wise Power (A ** B):")
print(power)