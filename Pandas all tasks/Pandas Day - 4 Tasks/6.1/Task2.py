"""
 Task 2: From a product code column like 'AB-1234-XY', extract: category (first 2 chars), ID (middle 4 digits), suffix (last 2 chars). 
"""

import pandas as pd

df = pd.DataFrame({
    "ProductCode": [
        "AB-1234-XY",
        "CD-5678-ZZ",
        "EF-9012-AA",
        "GH-3456-BB"
    ]
})

print("Original DataFrame:")
print(df)

df[["Category", "ID", "Suffix"]] = df["ProductCode"].str.extract(
    r"^([A-Z]{2})-(\d{4})-([A-Z]{2})$"
)

print("\n----- EXTRACTED PRODUCT DETAILS -----")
print(df)