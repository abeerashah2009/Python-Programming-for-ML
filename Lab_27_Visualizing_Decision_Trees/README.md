# Lab 27: Visualizing Decision Trees

## Objectives

- Understand Decision Tree structure.
- Visualize trees using Graphviz.
- Interpret decision rules and leaf nodes.
- Understand Gini impurity and feature splits.
- Examine tree depth and feature importance.

## Tools and Technologies

- Python 3.12
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Graphviz

## Dataset

The Iris dataset from Scikit-learn was used.

- Samples: 150
- Features: 4
- Classes: 3

## Task 1: Environment and Libraries

Python libraries and the Graphviz system tool were installed and verified.

Result: TASK 1 PASSED

## Task 2: Generate Decision Tree Visualization

A DecisionTreeClassifier was trained using the Iris dataset.

- Random state: 0
- Training accuracy: 1.0 (100%)
- Tree depth: 5
- Leaf nodes: 9
- Split criterion: Gini

The tree was exported into:
- iris.dot
- iris.png

Text decision rules were generated using export_text().

Result: TASK 2 PASSED

## Task 3: Interpret the Tree Diagram

### Node Representation

Each internal node represents a feature-based decision.

### Leaf Nodes

Leaf nodes represent the final predicted class.

### Gini Impurity

Gini impurity measures how mixed the classes are at a node.
The classifier uses Gini as its default split criterion.

### Feature Splits

The root split feature was petal width (cm).

### Tree Depth

The trained tree has a depth of 5 and 9 leaf nodes.

### Feature Importance

| Feature | Importance |
|---|---:|
| Petal width | 0.922611 |
| Petal length | 0.064056 |
| Sepal width | 0.013333 |
| Sepal length | 0.000000 |

Result: TASK 3 PASSED

## Files

- tree_lab.py: Complete Python implementation.
- iris.png: Decision Tree visualization.
- iris.dot: Graphviz source file.
- requirements.txt: Python dependencies.
- evidence/output.txt: Execution results.
- evidence/environment.txt: Environment details.
- evidence/iris.png: Visualization evidence.
- evidence/iris.dot: DOT source evidence.

## Conclusion

This lab demonstrated how to train and visualize
a Decision Tree using Scikit-learn and Graphviz.

The tree structure, decision rules, Gini criterion,
depth, leaf nodes, and feature importance were
examined using the Iris dataset.

All lab tasks were completed successfully.
