"""
Task 4: Without using loops, use applymap (or df.map in newer pandas) to round every numeric cell in a DataFrame to 2 decimal places. 
"""

import pandas as pd
from numbers import Number

df = pd.DataFrame({
    "Name": ["Riya", "Aarav", "Om", "Mira"],
    "Math": [88.456, 72.789, 95.123, 77.567],
    "Fare": [7.2567, 71.2833, 8.0500, 53.1098],
    "Age": [21, 22, 20, 21]
})

print("Original DataFrame:")
print(df)

rounded_df = df.map(
    lambda x: round(x, 2) if isinstance(x, Number) else x
)

print("\nRounded DataFrame:")
print(rounded_df)