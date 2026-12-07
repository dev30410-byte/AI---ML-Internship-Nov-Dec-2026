# Task 6.3.4: Create a 6×4 array, split it into 3 equal pieces along the row axis, and print each piece. 

import numpy as np

arr = np.arange(1, 25).reshape(6, 4)

pieces = np.split(arr, 3, axis=0)

print("Original 6×4 Array:")
print(arr)

print("\nSplit Arrays:")

for i, piece in enumerate(pieces, start=1):
    print(f"\nPiece {i}:")
    print(piece)
    print("Shape:", piece.shape)