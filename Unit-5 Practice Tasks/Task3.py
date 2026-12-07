"""
Task 3. Marks analyzer
Take 5 marks using a loop and store them in a list. Print the total, the average, the highest, the lowest, how many marks are above the average, and the marks in ascending order. Then show the difference between marks.sort() and sorted(marks) by printing what each one returns.
Bonus: print the second largest mark. Hint: remove duplicates first with set(marks).
"""

# Create an empty list
marks = []

# Take 5 marks from the user
for i in range(5):
    mark = int(input(f"Enter mark {i + 1}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

above_average = [mark for mark in marks if mark > average]

ascending = sorted(marks)

print("\n----- MARKS ANALYSIS -----")

print("Original Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Marks Above Average:", len(above_average))
print("Ascending Order:", ascending)


print("\n----- SORT VS SORTED -----")

sort_copy = marks.copy()

sort_result = sort_copy.sort()

print("Return value of sort():", sort_result)
print("List after sort():", sort_copy)

sorted_result = sorted(marks)

print("Return value of sorted():", sorted_result)
print("Original list after sorted():", marks)


unique_marks = sorted(set(marks))

if len(unique_marks) >= 2:
    print("\nSecond Largest Mark:", unique_marks[-2])
else:
    print("\nSecond Largest Mark: Not available (all marks are identical)")