"""
 Task 4: Filter out passenger classes with fewer than 200 passengers. How many passengers remain? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

filtered = df.groupby("pclass").filter(
    lambda group: len(group) >= 200
)

print("Original Class Counts:")
print(df["pclass"].value_counts().sort_index())

print("\nFiltered Class Counts:")
print(filtered["pclass"].value_counts().sort_index())

print("\nTotal Passengers Remaining:", len(filtered))