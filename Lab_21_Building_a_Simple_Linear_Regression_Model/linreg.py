
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Task 1: Load and inspect dataset
print("TASK 1: LOAD DATASET")
housing = fetch_california_housing(as_frame=True)
df = housing.frame

print("Dataset shape:", df.shape)
print("\nFirst five rows:\n", df.head())
print("\nSummary statistics:\n", df.describe())
print("\nMissing values:\n", df.isnull().sum())

assert df.shape == (20640, 9)
assert df.isnull().sum().sum() == 0
print("Dataset verification passed")

# Task 2: Split features and target
print("\nTASK 2: SPLIT DATA")
X = df.drop("MedHouseVal", axis=1)
y = df["MedHouseVal"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train rows:", len(X_train), "Test rows:", len(X_test))

assert len(X_train) == 16512
assert len(X_test) == 4128
print("Data split verification passed")

# Task 3: Train Linear Regression model
print("\nTASK 3: TRAIN MODEL")
lin_reg_model = LinearRegression()
lin_reg_model.fit(X_train, y_train)

print("Coefficients:", dict(zip(X.columns, lin_reg_model.coef_.round(4))))
print("Intercept:", lin_reg_model.intercept_)

# Make predictions and evaluate
y_pred = lin_reg_model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMean Squared Error:", mse)
print("R-squared:", r2)

assert np.isfinite(mse) and mse > 0
assert np.isfinite(r2)
print("Model evaluation passed")

# Task 4: Visualize actual vs predicted values
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted Prices")
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linewidth=2
)
plt.tight_layout()
plt.savefig("scatter.png", dpi=100)
plt.close()

print("\nALL TASKS PASSED")
