import pandas as pd

# Task 1: Create a Pandas Series
data = [10, 20, 30, 40, 50]
series = pd.Series(data)
print("--- Series ---")
print(series)

# Series with custom indexes
series_with_index = pd.Series(data, index=['a', 'b', 'c', 'd', 'e'])
print("--- Series with custom index ---")
print(series_with_index)

# Task 2: Build a DataFrame from a dictionary
data_dict = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data_dict)
print("--- DataFrame ---")
print(df)

# Task 3: Access and modify DataFrame elements
print("--- Name column ---")
print(df['Name'])

print("--- First row ---")
print(df.loc[0])

df.loc[0, 'Age'] = 26
print("--- After modifying Age ---")
print(df)

df['Country'] = ['USA', 'USA', 'USA']
print("--- After adding Country ---")
print(df)
