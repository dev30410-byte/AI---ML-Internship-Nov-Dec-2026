"""
Task 2. Shopping list manager
Start with cart = ["milk", "bread"]. Do these steps in order and print the list after each one: add "eggs" at the end, insert "butter" at position 1, extend with ["rice", "dal"], remove "bread", and pop the last item (print what you popped). At the end print the position of "rice" and how many times "milk" appears.
Predict the list after every step before you run the code.

"""

cart = ["milk", "bread"]

print("Initial Cart:", cart)

cart.append("eggs")
print("\nAfter append:", cart)

cart.insert(1, "butter")
print("After insert:", cart)

cart.extend(["rice", "dal"])
print("After extend:", cart)

cart.remove("bread")
print("After remove:", cart)

popped_item = cart.pop()
print("Popped Item:", popped_item)
print("After pop:", cart)

print("\nPosition of rice:", cart.index("rice"))
print("Occurrences of milk:", cart.count("milk"))