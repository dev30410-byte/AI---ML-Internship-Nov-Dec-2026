"""
  Task 4: From an email column, extract the domain (e.g., 'gmail' from 'user@gmail.com') using str.extract with a regex group. 
"""

import pandas as pd

df = pd.DataFrame({
    "Email": [
        "riya@gmail.com",
        "aarav@yahoo.com",
        "om@outlook.com",
        "mira@gmail.com",
        "kabir@hotmail.com"
    ]
})

df["Domain"] = df["Email"].str.extract(r"@([^.]+)\.")

print("----- EMAIL DOMAIN EXTRACTION -----")
print(df)