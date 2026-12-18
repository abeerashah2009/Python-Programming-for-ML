
import numpy as np
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Task 1: Load binary classification dataset
iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

# Keep only classes 0 and 1
X = X[y != 2]
y = y[y != 2]

print("Samples:", X.shape[0], "Classes:", sorted(y.unique()))

# Task 2: Split dataset and train model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=200, solver="liblinear")
model.fit(X_train, y_train)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)

# Task 3: Make predictions and evaluate accuracy
y_pred = model.predict(X_test)
probabilities = model.predict_proba(X_test.iloc[:2])

print("Probabilities for first 2 test rows:")
print(probabilities)

accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.2f}")

# Automated verification
assert X.shape == (100, 4)
assert sorted(y.unique()) == [0, 1]
assert len(X_train) == 80
assert len(X_test) == 20
assert probabilities.shape == (2, 2)
assert np.allclose(probabilities.sum(axis=1), 1.0)
assert accuracy >= 0.95

print("Probability checks: PASS")
print("Accuracy check: PASS")
print("ALL CHECKS PASSED")
