import pandas as pd
df = pd.read_parquet("data/processed/analytics_parquet")
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())


import pandas as pd

df = pd.read_parquet("data/processed/analytics_parquet")

print("Columns:")
print(df.columns.tolist())

print("\nFirst 20 mobility rows:")
print(
    df[
        [
            "WORKPLACES_CHANGE_PERC",
            "RESIDENTIAL_CHANGE_PERC",
            "RETAIL_AND_RECREATION_CHANGE_PERC",
            "PARKS_CHANGE_PERC",
        ]
    ].head(20)
)

print("\nMissing values:")
print(
    df[
        [
            "WORKPLACES_CHANGE_PERC",
            "RESIDENTIAL_CHANGE_PERC",
            "RETAIL_AND_RECREATION_CHANGE_PERC",
            "PARKS_CHANGE_PERC",
        ]
    ].isna().sum()
)