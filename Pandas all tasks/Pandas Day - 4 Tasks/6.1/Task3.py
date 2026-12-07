"""
Task 3: From Titanic 'who' column, use str.contains to find all passengers whose name contains 'Mr' or 'Mrs'. Count each group. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print("Unique Values:")
print(df["who"].unique())

mr_mask = df["who"].str.contains(r"\bMr\b", case=False, na=False)

mrs_mask = df["who"].str.contains(r"\bMrs\b", case=False, na=False)

print("\n----- SEARCH RESULTS -----")
print("Mr Count:", mr_mask.sum())
print("Mrs Count:", mrs_mask.sum())