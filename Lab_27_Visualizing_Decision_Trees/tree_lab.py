import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import graphviz

from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import load_iris
from sklearn import tree
from sklearn.tree import export_text

# Task 1: Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

print("Dataset shape:", X.shape)
print("Features:", iris.feature_names)
print("Classes:", list(iris.target_names))

# Task 2: Train Decision Tree
clf = DecisionTreeClassifier(random_state=0)
clf.fit(X, y)

accuracy = clf.score(X, y)
print("\nTraining accuracy:", accuracy)

# Export DOT and PNG visualization
dot_data = tree.export_graphviz(
    clf,
    out_file=None,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True,
    special_characters=True
)

graph = graphviz.Source(dot_data)
graph.render("iris", format="png")

with open("iris.dot", "w") as f:
    f.write(dot_data)

print("Depth:", clf.get_depth(), "Leaves:", clf.get_n_leaves())

# Text representation
rules = export_text(clf, feature_names=iris.feature_names)
print("\nDecision Tree Rules:\n")
print(rules)

# Task 3: Interpret tree characteristics
print("\nTree Interpretation:")
print("Root split feature:", iris.feature_names[clf.tree_.feature[0]])
print("Tree depth:", clf.get_depth())
print("Leaf nodes:", clf.get_n_leaves())
print("Split criterion:", clf.criterion)

importance = pd.DataFrame({
    "Feature": iris.feature_names,
    "Importance": clf.feature_importances_
}).sort_values("Importance", ascending=False)

print("\nFeature Importance:\n")
print(importance.to_string(index=False))

assert X.shape == (150, 4)
assert clf.get_depth() > 0
assert clf.get_n_leaves() > 0
assert accuracy >= 0.90

print("\nTASK 1 PASSED")
print("TASK 2 PASSED")
print("TASK 3 PASSED")
print("ALL LAB TASKS PASSED")
