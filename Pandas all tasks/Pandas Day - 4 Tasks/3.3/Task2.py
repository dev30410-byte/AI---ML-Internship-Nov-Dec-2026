"""
 Task 2: You have two monthly sales DataFrames (same columns). Concatenate them into a single yearly DataFrame. Add a Month column before concatenating. 
"""

import pandas as pd

jan_sales = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [50000, 30000, 20000]
})

feb_sales = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [60000, 35000, 25000]
})

jan_sales["Month"] = "January"
feb_sales["Month"] = "February"

yearly_sales = pd.concat(
    [jan_sales, feb_sales],
    ignore_index=True
)

print("----- JANUARY SALES -----")
print(jan_sales)

print("\n----- FEBRUARY SALES -----")
print(feb_sales)

print("\n----- YEARLY SALES -----")
print(yearly_sales)