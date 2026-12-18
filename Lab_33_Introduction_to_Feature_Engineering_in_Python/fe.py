import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor

# Task 1.1: Load and inspect dataset
df = pd.read_csv("sample_data.csv")
print("TASK 1: DATASET PREVIEW")
print(df.head())
print("\nDataset shape:", df.shape)

# Task 1.2: Explore data patterns
sns.pairplot(df)
plt.savefig("pair.png", dpi=120)
plt.close("all")
print("\nPairplot saved: pair.png")

# Task 2.1: Mathematical transformations
df["feature_square"] = df["existing_feature"] ** 2
df["feature_log"] = np.log1p(df["existing_feature"])
df["feature_sqrt"] = np.sqrt(df["existing_feature"])

print("\nTASK 2.1: TRANSFORMED FEATURES")
print(df[[
    "existing_feature",
    "feature_square",
    "feature_log",
    "feature_sqrt"
]].head(3))

# Task 2.2: Interaction feature
df["feature_interaction"] = df["feature1"] * df["feature2"]
print("\nTASK 2.2: FEATURE COLUMNS")
print(df.columns.tolist())

# Task 3.1: Correlation analysis and heatmap
correlation_matrix = df.corr(numeric_only=True)
print("\nTASK 3.1: CORRELATION WITH TARGET")
print(correlation_matrix["target"].sort_values(ascending=False))

plt.figure(figsize=(9, 7))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm")
plt.tight_layout()
plt.savefig("corr.png", dpi=120)
plt.close("all")
print("\nCorrelation heatmap saved: corr.png")

# Task 3.2: Random Forest feature importance
X = df.drop("target", axis=1)
y = df["target"]

model = RandomForestRegressor(random_state=1)
model.fit(X, y)

feature_importance = pd.DataFrame({
    "feature": X.columns,
    "importance": model.feature_importances_
}).sort_values(by="importance", ascending=False)

print("\nTASK 3.2: RANDOM FOREST FEATURE IMPORTANCE")
print(feature_importance.to_string(index=False))

# Final assertions
assert df.shape == (200, 8)
assert np.isfinite(df.select_dtypes(include="number")).all().all()
assert len(feature_importance) == 7
assert np.isclose(feature_importance["importance"].sum(), 1.0)
assert model.predict(X).shape == (200,)

print("\nALL FEATURE ENGINEERING TASKS PASSED")
