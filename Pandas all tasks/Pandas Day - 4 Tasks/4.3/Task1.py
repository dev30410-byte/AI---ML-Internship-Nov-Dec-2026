"""
Task 1: Build a pivot table: mean and std of age grouped by pclass (rows) and survived (columns). Include totals. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

pivot = pd.pivot_table(
    df,
    values="age",
    index="pclass",
    columns="survived",
    aggfunc=["mean", "std"],
    margins=True,
    margins_name="Total"
)

print("----- AGE STATISTICS BY CLASS AND SURVIVAL -----")
print(pivot.round(2))