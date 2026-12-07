"""
Task 5. A grid of numbers
Use matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]. Print row 1, the element in row 1 column 2, the whole second column, the main diagonal (1, 5, 9) and the sum of each row.
Bonus: build the transpose (rows become columns) using nested loops.
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Row 1:", matrix[1])

print("Element at Row 1, Column 2:", matrix[1][2])

second_column = [row[1] for row in matrix]
print("Second Column:", second_column)

diagonal = [matrix[i][i] for i in range(3)]
print("Main Diagonal:", diagonal)

row_sums = [sum(row) for row in matrix]
print("Sum of Each Row:", row_sums)

transpose = []

for col in range(len(matrix[0])):
    new_row = []

    for row in range(len(matrix)):
        new_row.append(matrix[row][col])

    transpose.append(new_row)

print("\nTransposed Matrix:")

for row in transpose:
    print(row)