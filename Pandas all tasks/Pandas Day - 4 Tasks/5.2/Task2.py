"""
Task 2: Use apply (axis=1) to create a column 'Outcome': 'Survived-Rich' (survived & fare>50), 'SurvivedPoor', 'Died-Rich', 'Died-Poor'. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

def classify_outcome(row):

    if row["survived"] == 1:
        if row["fare"] > 50:
            return "Survived-Rich"
        else:
            return "SurvivedPoor"

    else:
        if row["fare"] > 50:
            return "Died-Rich"
        else:
            return "Died-Poor"


df["Outcome"] = df.apply(classify_outcome, axis=1)


print("----- PASSENGER OUTCOMES -----")
print(df[["survived", "fare", "Outcome"]].head(10))


print("\n----- OUTCOME DISTRIBUTION -----")
print(df["Outcome"].value_counts())