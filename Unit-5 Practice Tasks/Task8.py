"""
Task 8. Student record
Create a dictionary with the keys name, roll_no and branch. Then:
•	Print the name.
•	Add a city, change the roll number to 102, and remove the branch with pop (print the removed value).
•	Loop three times: once for the keys, once for the values and once for key : value pairs.
•	Compare student["phone"] with student.get("phone") and student.get("phone", "not given"). What happens in each case?
•	Check whether "name" and "phone" are in the dictionary.

"""

student = {
    "name": "Riya",
    "roll_no": 101,
    "branch": "BCA"
}
print("Student Name:", student["name"])


student["city"] = "Vadodara"
student["roll_no"] = 102

removed_branch = student.pop("branch")

print("\nRemoved Branch:", removed_branch)
print("Updated Dictionary:", student)


print("\nDictionary Keys:")
for key in student.keys():
    print(key)


print("\nDictionary Values:")
for value in student.values():
    print(value)


print("\nKey-Value Pairs:")
for key, value in student.items():
    print(f"{key}: {value}")


print("\nAccessing Missing Key:")

try:
    print(student["phone"])
except KeyError as e:
    print("Error:", e)


print("\nUsing get():")
print("Phone:", student.get("phone"))

print("Phone:", student.get("phone", "not given"))


print("\nKey Existence:")
print("Is 'name' present?", "name" in student)
print("Is 'phone' present?", "phone" in student)