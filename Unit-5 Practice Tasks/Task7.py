"""
Task 7. Set lab
Use python_course = {"Riya", "Aarav", "Om", "Mira"} and ml_course = {"Om", "Mira", "Kabir", "Diya"}. Find the students who are in both courses, only in the Python course, in either course, and in exactly one course. Print with sorted() so the order is stable.
Then remove the duplicates from emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"] and print how many there were before and after.
Finally, try remove(10) and discard(10) on the set {1, 2, 3}. Explain the difference.

"""


python_course = {"Riya", "Aarav", "Om", "Mira"}
ml_course = {"Om", "Mira", "Kabir", "Diya"}

both_courses = python_course.intersection(ml_course)

only_python = python_course.difference(ml_course)

either_course = python_course.union(ml_course)

exactly_one = python_course.symmetric_difference(ml_course)

print("----- SET OPERATIONS -----")

print("Students in Both Courses:", sorted(both_courses))
print("Only in Python Course:", sorted(only_python))
print("Students in Either Course:", sorted(either_course))
print("Students in Exactly One Course:", sorted(exactly_one))

# Removing Duplicate Emails

emails = [
    "a@x.com",
    "b@x.com",
    "a@x.com",
    "c@x.com",
    "b@x.com"
]

unique_emails = sorted(set(emails))

print("\n----- EMAIL DUPLICATES -----")

print("Original Emails:", emails)
print("Emails Before:", len(emails))
print("Unique Emails:", unique_emails)
print("Emails After:", len(unique_emails))

# PART 3: remove() vs discard()

numbers = {1, 2, 3}

print("\n----- REMOVE VS DISCARD -----")

try:
    numbers.remove(10)
except KeyError:
    print("remove(10): KeyError - Element not found!")

numbers.discard(10)

print("discard(10): No error occurred.")
print("Final Set:", sorted(numbers))