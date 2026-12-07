"""
 Task 3: Pivot Titanic to show total fare collected per class per embarkation port. Which port generated the most revenue in each class? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

pivot = pd.pivot_table(
    df,
    values="fare",
    index="pclass",
    columns="embarked",
    aggfunc="sum"
)

print("----- TOTAL REVENUE BY CLASS AND PORT -----")
print(pivot.round(2))

best_port = pivot.idxmax(axis=1)
max_revenue = pivot.max(axis=1)

print("\n----- HIGHEST REVENUE PORT -----")

for pclass in pivot.index:
    print(
        f"Class {pclass}: {best_port[pclass]} "
        f"(${max_revenue[pclass]:.2f})"
    )