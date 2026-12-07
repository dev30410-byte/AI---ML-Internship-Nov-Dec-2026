"""
Task 3: Use pd.cut to bin ages into 5 equal-width bands. Then use pd.qcut for 5 quantile-based bands. Compare the distribution. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

df["Age_Cut"] = pd.cut(df["age"], bins=5)

df["Age_Qcut"] = pd.qcut(df["age"], q=5)

print("----- EQUAL-WIDTH BINS (pd.cut) -----")
print(df["Age_Cut"].value_counts(sort=False))

print("\n----- QUANTILE BINS (pd.qcut) -----")
print(df["Age_Qcut"].value_counts(sort=False))

comparison = pd.DataFrame({
    "Equal_Width": df["Age_Cut"].value_counts(sort=False),
    "Quantile_Based": df["Age_Qcut"].value_counts(sort=False)
})

print("\n----- DISTRIBUTION COMPARISON -----")
print(comparison)

# Check missing age values
print("\nMissing Age Values:", df["age"].isna().sum())