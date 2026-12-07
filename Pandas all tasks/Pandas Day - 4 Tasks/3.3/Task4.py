"""
 Task 4: Detect duplicate rows after a merge. Use df.duplicated() to find and df.drop_duplicates() to remove them. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

class_mapping = pd.DataFrame({
    "pclass": [1, 2, 3],
    "class_label": ["First", "Second", "Third"]
})

df = pd.merge(df, class_mapping, on="pclass", how="left")

duplicates = df.duplicated()

print("----- DUPLICATE DETECTION -----")
print("Duplicate Rows:")
print(df[duplicates])

print("\nTotal Duplicate Rows:", duplicates.sum())


df_cleaned = df.drop_duplicates()

print("\n----- AFTER REMOVING DUPLICATES -----")
print("Original Shape:", df.shape)
print("Updated Shape:", df_cleaned.shape)

print("\nRemaining Duplicates:", df_cleaned.duplicated().sum())