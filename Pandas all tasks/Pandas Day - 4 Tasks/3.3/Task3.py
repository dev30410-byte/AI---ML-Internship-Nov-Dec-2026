"""
  Task 3: Merge Titanic with a separate DataFrame mapping pclass → class_label ('First','Second','Third'). Verify all rows have a label. z
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

class_mapping = pd.DataFrame({
    "pclass": [1, 2, 3],
    "class_label": ["First", "Second", "Third"]
})

merged_df = pd.merge(
    df,
    class_mapping,
    on="pclass",
    how="left"
)

print("----- CLASS MAPPING -----")
print(class_mapping)

print("\n----- MERGED DATAFRAME -----")
print(merged_df[["pclass", "class_label", "sex", "fare"]].head(10))

print("\n----- VERIFICATION -----")
print("Total Rows:", len(merged_df))
print("Missing Class Labels:", merged_df["class_label"].isnull().sum())

print("All Rows Have Labels:",
      merged_df["class_label"].notna().all())