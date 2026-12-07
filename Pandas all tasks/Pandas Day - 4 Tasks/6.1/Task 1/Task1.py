"""
Task 1: Load a CSV with messy names (mixed case, extra spaces). Clean: strip, title-case, extract first and last name into separate columns. 
"""

import pandas as pd

df = pd.read_csv("names.csv")

print("Original Names:")
print(df)


df["Name"] = (
    df["Name"]
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)

name_parts = df["Name"].str.split()

df["FirstName"] = name_parts.str[0]
df["LastName"] = name_parts.str[-1]

print("\n----- CLEANED NAMES -----")
print(df)