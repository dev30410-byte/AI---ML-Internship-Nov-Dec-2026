"""
Task 3: Add a column class_median_age = median age within each pclass using transform. Then add a flag IsOlderThanClassMedian. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

df["class_median_age"] = (
    df.groupby("pclass")["age"].transform("median")
)

df["IsOlderThanClassMedian"] = (
    df["age"] > df["class_median_age"]
).astype("boolean")

df.loc[df["age"].isna(), "IsOlderThanClassMedian"] = pd.NA

print("----- UPDATED DATAFRAME -----")

print(df[[
    "pclass",
    "age",
    "class_median_age",
    "IsOlderThanClassMedian"
]].head(10))

print("\n----- MEDIAN AGE BY CLASS -----")
print(df.groupby("pclass")["age"].median())

print("\n----- FLAG DISTRIBUTION -----")
print(df["IsOlderThanClassMedian"].value_counts(dropna=False))