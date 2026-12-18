import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import KFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Task 1: Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

print("Samples:", X.shape[0], "Features:", X.shape[1])

# Task 2: Implement 5-Fold Cross-Validation
k = 5
kf = KFold(n_splits=k, shuffle=True, random_state=42)
model = LogisticRegression(max_iter=500, solver="newton-cg")

accuracies = []

for train_index, test_index in kf.split(X):
    X_train, X_test = X[train_index], X[test_index]
    y_train, y_test = y[train_index], y[test_index]

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    accuracies.append(accuracy_score(y_test, predictions))

print("Accuracies for each fold:",
      [round(a, 4) for a in accuracies])

# Task 3: Overall performance
average_accuracy = np.mean(accuracies)
std_accuracy = np.std(accuracies)

print(f"Average accuracy across {k} folds: {average_accuracy:.4f}")
print(f"Standard deviation: {std_accuracy:.4f}")

# Built-in cross-validation comparison
scores = cross_val_score(model, X, y, cv=kf)

print("cross_val_score:", np.round(scores, 4))

# Validation
assert len(accuracies) == 5
assert np.allclose(accuracies, scores)
assert 0 <= average_accuracy <= 1
assert std_accuracy < 0.1

print("\nALL LAB TASKS PASSED")
