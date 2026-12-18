import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load Iris dataset
data = load_iris()
X = data.data
y = data.target

# Task 1: 80/20 split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("TASK 1: TRAIN TEST SPLIT")
print("Training data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

# Task 2: Verify sizes and no overlap
indices = np.arange(len(X))
train_idx, test_idx = train_test_split(
    indices, test_size=0.2, random_state=42
)

print("\nTASK 2: TRAINING VS TESTING")
print("Total rows:", len(train_idx) + len(test_idx))
print("Original rows:", len(X))
print("Overlap:", len(set(train_idx) & set(test_idx)))
print("Training data is used to fit the model.")
print("Testing data evaluates performance on unseen data.")
print("Testing helps identify overfitting and check generalization.")

# Task 3: Compare split ratios
print("\nTASK 3: SPLIT RATIOS")
for size in (0.1, 0.2, 0.3):
    train, test, _, _ = train_test_split(
        X, y, test_size=size, random_state=42
    )
    print(f"{int((1-size)*100)}/{int(size*100)}:",
          train.shape, test.shape)

# Stratification comparison
print("\nSTRATIFICATION")
print("Without stratify:", np.bincount(y_test))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("With stratify:   ", np.bincount(y_test))
print(pd.Series(y_test).value_counts().sort_index().to_string())

# Automatic validation
assert X_train.shape == (120, 4)
assert X_test.shape == (30, 4)
assert len(train_idx) + len(test_idx) == 150
assert len(set(train_idx) & set(test_idx)) == 0
assert np.array_equal(np.bincount(y_test), [10, 10, 10])

print("\nALL LAB TASKS PASSED")
