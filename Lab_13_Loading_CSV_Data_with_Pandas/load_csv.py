import pandas as pd

# Task 1: Load CSV data
df = pd.read_csv('employees.csv')
print("Shape (rows, columns):", df.shape)

# Task 2: Preview and inspect data
print(df.head())
print()
df.info()

# Task 3: Identify missing values
print()
print("Missing values per column:")
print(df.isnull().sum())

# Optional terminal-friendly missing-data percentages
print()
print("Missing values percentage:")
print((df.isnull().mean() * 100).round(1))
