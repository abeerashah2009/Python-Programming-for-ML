import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix, accuracy_score, precision_score,
    recall_score, f1_score
)

# Load and explore Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

df = pd.DataFrame(
    data=np.c_[X, y],
    columns=iris.feature_names + ["target"]
)
print(df.head())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
print("Train/test sizes:", len(X_train), len(X_test))

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Generate predictions
y_pred = model.predict(X_test)
print("First 10 predictions:", y_pred[:10])

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("Confusion matrix:")
print(cm)

# Save heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=iris.target_names,
    yticklabels=iris.target_names
)
plt.ylabel("Actual")
plt.xlabel("Predicted")
plt.title("Confusion Matrix")
plt.savefig("cm.png", dpi=100, bbox_inches="tight")
plt.close()

# Calculate TP, FP, FN, TN per class
total = cm.sum()
precisions, recalls, f1s = [], [], []

for i, name in enumerate(iris.target_names):
    tp = cm[i, i]
    fp = cm[:, i].sum() - tp
    fn = cm[i, :].sum() - tp
    tn = total - tp - fp - fn

    p = tp / (tp + fp) if (tp + fp) else 0.0
    r = tp / (tp + fn) if (tp + fn) else 0.0
    f = 2 * p * r / (p + r) if (p + r) else 0.0

    precisions.append(p)
    recalls.append(r)
    f1s.append(f)

    print(f"{name:12s} TP={tp} FP={fp} FN={fn} TN={tn}")

# Scikit-learn evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="macro")
recall = recall_score(y_test, y_pred, average="macro")
f1 = f1_score(y_test, y_pred, average="macro")

print(f"Accuracy:  {accuracy:.2f}")
print(f"Precision: {precision:.2f} (macro)")
print(f"Recall:    {recall:.2f} (macro)")
print(f"F1 Score:  {f1:.2f} (macro)")

# Compare manual and Scikit-learn calculations
print("Hand accuracy :", round(float(np.trace(cm) / total), 2))
print("Hand precision:", round(float(np.mean(precisions)), 2))
print("Hand recall   :", round(float(np.mean(recalls)), 2))
print("Hand F1       :", round(float(np.mean(f1s)), 2))

match = (
    np.isclose(np.mean(precisions), precision)
    and np.isclose(np.mean(recalls), recall)
    and np.isclose(np.mean(f1s), f1)
)
print("Match:", match)

assert len(y_test) == 45
assert cm.sum() == 45
assert match
assert accuracy == 1.0
print("ALL CHECKS PASSED")
