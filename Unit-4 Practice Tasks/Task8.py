"""
Task 8. Grade function
Write grade(percent). The bands are: 90 and above is A, 75 to 89 is B, 60 to 74 is C, 40 to 59 is D, below 40 is F. For a value below 0 or above 100, return "Invalid". Test it with a for loop over [95, 78, 61, 40, 12, 105].
"""

def grade(percent):

    if percent < 0 or percent > 100:
        return "Invalid"

    elif percent >= 90:
        return "A"

    elif percent >= 75:
        return "B"

    elif percent >= 60:
        return "C"

    elif percent >= 40:
        return "D"

    else:
        return "F"


marks = [95, 78, 61, 40, 12, 105]

for percent in marks:
    print(f"Percentage: {percent} | Grade: {grade(percent)}")