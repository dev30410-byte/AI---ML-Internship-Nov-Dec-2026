"""
 Task 1: Create a Students table (id, name, age) and a Grades table (id, subject, marks). Perform all 4 join types and explain the row count difference. 
"""

import pandas as pd

students = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "name": ["Riya", "Aarav", "Om", "Mira"],
    "age": [21, 22, 20, 21]
})

grades = pd.DataFrame({
    "id": [1, 1, 2, 4, 5],
    "subject": ["Math", "Science", "Math", "English", "Math"],
    "marks": [90, 85, 78, 88, 60]
})

print("----- STUDENTS TABLE -----")
print(students)

print("\n----- GRADES TABLE -----")
print(grades)

inner = pd.merge(students, grades, on="id", how="inner")

print("\n----- INNER JOIN -----")
print(inner)
print("Rows:", len(inner))


left = pd.merge(students, grades, on="id", how="left")

print("\n----- LEFT JOIN -----")
print(left)
print("Rows:", len(left))


right = pd.merge(students, grades, on="id", how="right")

print("\n----- RIGHT JOIN -----")
print(right)
print("Rows:", len(right))


outer = pd.merge(students, grades, on="id", how="outer")

print("\n----- OUTER JOIN -----")
print(outer)
print("Rows:", len(outer))