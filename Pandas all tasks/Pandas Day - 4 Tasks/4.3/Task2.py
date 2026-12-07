"""
Task 2: Use crosstab to show percentage survival by sex AND embarked port. Which combination had the highest survival rate? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

survival = pd.crosstab(
    index=df["sex"],
    columns=df["embarked"],
    values=df["survived"],
    aggfunc="mean"
) * 100

survival = survival.round(2)

print("----- SURVIVAL RATE BY SEX AND PORT -----")
print(survival)

best_group = survival.stack().idxmax()
best_rate = survival.stack().max()

print("\n----- HIGHEST SURVIVAL RATE -----")
print("Combination:", best_group)
print(f"Survival Rate: {best_rate:.2f}%")