"""
Task 4. The copy trap
Run this and explain the output:
a = [1, 2, 3]
b = a
b.append(4)
print(a)
Then make a real copy with a.copy() and again with a[:], and show that a no longer changes.
Bonus: run rows = [[1, 2], [3, 4]], then copy = rows.copy(), then copy[0][0] = 99, then print(rows). Explain the surprise. (Remember this idea: NumPy arrays behave in a similar way.)
"""

a = [1, 2, 3]

b = a.copy()

b.append(4)

print("Original List:", a)
print("Copied List:", b)