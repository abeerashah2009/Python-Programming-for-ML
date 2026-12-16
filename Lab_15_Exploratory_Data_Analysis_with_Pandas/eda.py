import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("iris.csv")

print("DATASET HEAD")
print(df.head())
print("\nDATASET INFO")
df.info()
print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nMISSING VALUES BEFORE")
print(df.isnull().sum())

num_cols = df.select_dtypes(include="number").columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

print("\nMISSING VALUES AFTER")
print(df.isnull().sum())

correlation_matrix = df.corr(numeric_only=True)
print("\nCORRELATION MATRIX")
print(correlation_matrix)

plt.figure()
df["petal length (cm)"].hist()
plt.title("Distribution of petal length (cm)")
plt.xlabel("petal length (cm)")
plt.ylabel("Frequency")
plt.savefig("hist.png")
plt.close()

plt.figure()
df.boxplot(column=["sepal length (cm)", "petal length (cm)"])
plt.title("Boxplot of sepal length and petal length")
plt.savefig("box.png")
plt.close()

print("\nEDA COMPLETE")
