"""
Task 6. Tuple lab
•	(a) Create point = (3, 4) and unpack it into x and y. Try point[0] = 10 and read the error.
•	(b) Create t = (10, 20, 30, 20). Print how many times 20 appears and the position of 30. Then print t + (40,) and t * 2.
•	(c) Swap two variables using a, b = b, a.
•	(d) Calculate the distance between (1, 2) and (4, 6) using unpacking. Distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
Bonus: write min_max(numbers) that returns both the smallest and largest number as a tuple.

"""

# (a)
point = (3, 4)

# Unpack tuple into variables
x, y = point

print("X:", x)
print("Y:", y)

# Try to modify the tuple
try:
    point[0] = 10
except TypeError as e:
    print("Error:", e)
    
# (b)

# Create a tuple
t = (10, 20, 30, 20)

# Count occurrences of 20
print("Occurrences of 20:", t.count(20))

# Find the position of 30
print("Position of 30:", t.index(30))

# Add another element using concatenation
print("After Concatenation:", t + (40,))

# Repeat the tuple twice
print("Tuple Repeated Twice:", t * 2)


# (c)

# Create two variables
a = 10
b = 20

print("Before Swapping:")
print("a =", a)
print("b =", b)

# Swap values
a, b = b, a

print("\nAfter Swapping:")
print("a =", a)
print("b =", b)

# (d)

# Define two points
point1 = (1, 2)
point2 = (4, 6)

# Unpack coordinates
x1, y1 = point1
x2, y2 = point2

# Calculate distance
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

# Display result
print("Point 1:", point1)
print("Point 2:", point2)
print("Distance:", distance)
