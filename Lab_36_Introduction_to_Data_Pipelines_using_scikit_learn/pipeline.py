import numpy as np
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Reproducibility
np.random.seed(42)

# Task 1: Load Iris dataset
data = load_iris()
X = data.data.copy()
y = data.target

# Inject missing values
rng = np.random.default_rng(42)
mask = rng.random(X.shape) < 0.1
X[mask] = np.nan

print("Missing values injected:", int(np.isnan(X).sum()))

# Task 1: Preprocessing pipeline
preprocessing_steps = [
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
]

preprocessing_pipeline = Pipeline(preprocessing_steps)

# Task 2: Integrate Logistic Regression
model_pipeline = Pipeline([
    ("preprocessing", preprocessing_pipeline),
    ("classifier", LogisticRegression(max_iter=200))
])

print("Pipeline steps:", list(model_pipeline.named_steps))

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Task 3: Cross-validation
scores = cross_val_score(model_pipeline, X_train, y_train, cv=5)

print("Cross-validation scores:", scores)
print("Mean cross-validation score: {:.2f}".format(scores.mean()))

# Train and evaluate
model_pipeline.fit(X_train, y_train)
predictions = model_pipeline.predict(X_test)

test_score = accuracy_score(y_test, predictions)

print("Test set score: {:.2f}".format(test_score))
print("\nClassification Report:")
print(classification_report(y_test, predictions, target_names=data.target_names))

# Final validation
assert np.isnan(X).sum() == 55
assert len(scores) == 5
assert 0 <= scores.mean() <= 1
assert 0 <= test_score <= 1
assert not np.isnan(model_pipeline.named_steps["preprocessing"].transform(X_test)).any()

print("ALL DATA PIPELINE TASKS PASSED")
