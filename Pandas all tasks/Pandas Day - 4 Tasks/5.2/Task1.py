"""
Task 1: Use map to replace Titanic 'embarked' codes (C/Q/S) with full names (Cherbourg/Queenstown/Southampton). 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

port_mapping = {
    "C": "Cherbourg",
    "Q": "Queenstown",
    "S": "Southampton"
}

df["embarked"] = df["embarked"].map(port_mapping)

print("Updated Embarkation Column:")
print(df[["embarked"]].head(10))

print("\nUnique Ports:")
print(df["embarked"].unique())

print("\nPassenger Count:")
print(df["embarked"].value_counts(dropna=False))