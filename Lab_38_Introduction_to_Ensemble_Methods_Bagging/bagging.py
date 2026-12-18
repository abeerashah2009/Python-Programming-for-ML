import numpy as np
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import BaggingClassifier
from sklearn.metrics import accuracy_score

# Task 2: Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Task 1 and 2: Bagging with Decision Tree estimator
base_estimator = DecisionTreeClassifier(random_state=42)

bagging_clf = BaggingClassifier(
    estimator=base_estimator,
    n_estimators=10,
    random_state=42
)

bagging_clf.fit(X_train, y_train)

# Evaluate Bagging
y_pred = bagging_clf.predict(X_test)
bagging_accuracy = accuracy_score(y_test, y_pred)

print(f"Bagging Classifier Accuracy: {bagging_accuracy:.2f}")

# Task 3: Single Decision Tree
single_tree_clf = DecisionTreeClassifier(random_state=42)
single_tree_clf.fit(X_train, y_train)

y_single_pred = single_tree_clf.predict(X_test)
single_accuracy = accuracy_score(y_test, y_single_pred)

print(f"Single Decision Tree Accuracy: {single_accuracy:.2f}")

# Compare models
print(
    f"Difference (bagging - single tree): "
    f"{bagging_accuracy - single_accuracy:.2f}"
)

# 5-fold cross-validation
tree_cv = cross_val_score(
    DecisionTreeClassifier(random_state=42), X, y, cv=5
)

bag_cv = cross_val_score(
    BaggingClassifier(
        estimator=DecisionTreeClassifier(random_state=42),
        n_estimators=10,
        random_state=42
    ),
    X, y, cv=5
)

print(f"5-fold CV single tree: {tree_cv.mean():.3f}")
print(f"5-fold CV bagging:     {bag_cv.mean():.3f}")

# Final checks
assert len(y_pred) == len(y_test)
assert len(y_single_pred) == len(y_test)
assert len(tree_cv) == 5
assert len(bag_cv) == 5
assert 0 <= bagging_accuracy <= 1
assert 0 <= single_accuracy <= 1

print("ALL BAGGING TASKS PASSED")
