import pandas as pd

df = pd.read_csv("example_data.csv")
print("Rows loaded:", len(df))

print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

dropped_df = df.dropna()
print("Rows before dropna:", len(df), "| after:", len(dropped_df))

df = df.fillna({
    "Age": df["Age"].mean(),
    "City": "Unknown"
})

print("\nMissing values after fillna:")
print(df.isnull().sum())

for col in ["Name", "City"]:
    df[col] = df[col].str.strip()

df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace("$", "", regex=False),
    errors="coerce"
)
df["Price"] = df["Price"].fillna(df["Price"].median())
df["Age"] = df["Age"].astype(float)

print("\nData types:")
print(df.dtypes)

df = df.rename(columns={
    "Name": "customer_name",
    "Age": "age",
    "City": "city",
    "Price": "price"
})

before = len(df)
df = df.drop_duplicates()

print(f"\nRows before drop_duplicates: {before} | after: {len(df)}")
print("Duplicates remaining:", df.duplicated().sum())
print("Missing values after cleaning:", int(df.isnull().sum().sum()))

df.to_csv("cleaned.csv", index=False)
print("\nCleaned data saved to cleaned.csv")
print(df.to_string(index=False))
