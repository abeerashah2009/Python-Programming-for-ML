import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

# Task 1: Load Iris dataset and train Gini tree
iris = datasets.load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

clf = DecisionTreeClassifier(random_state=42)
clf.fit(X_train, y_train)

gini_accuracy = clf.score(X_test, y_test)
print("Gini tree test accuracy:", gini_accuracy)
assert gini_accuracy >= 0.90
print("TASK 1 PASSED")

# Task 2: Display tree rules
tree_rules = export_text(clf, feature_names=iris.feature_names)
print("\nDecision Tree Rules:\n")
print(tree_rules)
print("TASK 2 PASSED")

# Task 3: Train entropy tree
clf_entropy = DecisionTreeClassifier(
    criterion="entropy", random_state=42
)
clf_entropy.fit(X_train, y_train)

entropy_accuracy = clf_entropy.score(X_test, y_test)
print("Entropy tree test accuracy:", entropy_accuracy)
assert entropy_accuracy >= 0.90

# Feature importance
importance_df = pd.DataFrame(
    {"Importance": clf.feature_importances_},
    index=iris.feature_names
)
print("\nFeature Importance:\n")
print(importance_df.sort_values(
    by="Importance", ascending=False
))

# Visualize and save tree
plt.figure(figsize=(20, 10))
plot_tree(
    clf,
    filled=True,
    feature_names=iris.feature_names,
    class_names=list(iris.target_names)
)
plt.savefig("tree.png", dpi=100, bbox_inches="tight")
plt.close()

print("\nTASK 3 PASSED")
print("ALL LAB TASKS PASSED")
