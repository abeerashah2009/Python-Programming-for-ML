
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Task 1: Generate regression dataset
X, y = make_regression(
    n_samples=500,
    n_features=5,
    noise=10.0,
    random_state=42
)

print("Dataset shape:", X.shape)
print("Target shape:", y.shape)

# Task 2: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])

# Task 3: Train regression model
model = LinearRegression()
model.fit(X_train, y_train)

print("Model trained successfully.")

# Task 4: Make predictions
y_pred = model.predict(X_test)

print("First 5 actual values:", y_test[:5])
print("First 5 predicted values:", y_pred[:5])

# Task 5: Evaluate model
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
print(f"R-squared (R2): {r2:.4f}")

# Task 6: Visualize actual vs predicted values
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    "r--",
    label="Perfect Prediction"
)
plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")
plt.title("Actual vs Predicted Values")
plt.legend()
plt.tight_layout()
plt.savefig("pred.png")
plt.close()

# Automated checks
assert X.shape == (500, 5)
assert X_train.shape[0] == 400
assert X_test.shape[0] == 100
assert len(y_pred) == 100
assert mse > 0
assert rmse > 0
assert r2 > 0.9

print("ALL CHECKS PASSED")
