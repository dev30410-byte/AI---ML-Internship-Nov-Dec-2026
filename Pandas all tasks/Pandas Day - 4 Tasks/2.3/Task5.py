"""
Task 5: Group by embarked port and compute: total passengers, survival rate, average fare. Sort by survival rate descending. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

summary = df.groupby("embarked").agg(
    total_passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    average_fare=("fare", "mean")
)

summary["survival_rate"] *= 100

summary = summary.sort_values(
    by="survival_rate",
    ascending=False
)

summary = summary.round(2)

print("----- SURVIVAL ANALYSIS BY EMBARKED PORT -----")
print(summary)