# Lab 26: Introduction to Decision Trees for ML

## Objectives

- Understand Decision Trees in Machine Learning.
- Train a Decision Tree classifier.
- Explore tree structure using text rules.
- Compare Gini and Entropy split criteria.
- Calculate feature importance.
- Visualize the trained Decision Tree.

## Tools and Technologies

- Python 3.12
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Iris Dataset

## Dataset

The Iris dataset is included in Scikit-learn.
It contains 150 samples, four input features, and three flower classes.

The dataset was divided into:
- 80% training data
- 20% testing data
- random_state = 42

## Task 1: Train a Decision Tree

A DecisionTreeClassifier was trained using the default Gini criterion.

Test accuracy: 1.0 (100%)

Result: TASK 1 PASSED

## Task 2: Explore Tree Structure

The export_text() function was used to display
the decision rules of the trained tree.

The rules show how feature values determine
the predicted Iris class.

Result: TASK 2 PASSED

## Task 3: Split Criteria and Feature Importance

Two splitting criteria were tested:

| Criterion | Test Accuracy |
|---|---:|
| Gini | 1.0 |
| Entropy | 1.0 |

### Feature Importance

| Feature | Importance |
|---|---:|
| Petal length | 0.906143 |
| Petal width | 0.077186 |
| Sepal width | 0.016670 |
| Sepal length | 0.000000 |

Petal length was the most important feature
for this trained Decision Tree.

### Visualization

The trained tree was visualized using plot_tree()
and saved as tree.png.

Result: TASK 3 PASSED

## Files

- tree.py: Complete lab implementation.
- tree.png: Decision Tree visualization.
- requirements.txt: Python dependencies.
- evidence/output.txt: Program output and results.
- evidence/environment.txt: Python and library versions.

## Conclusion

This lab demonstrated how to train and evaluate
a Decision Tree classifier using Scikit-learn.

The Gini and Entropy models both achieved 100%
test accuracy on the selected Iris test split.

Tree rules, feature importance, and visualization
helped explain how the model makes predictions.

All lab tasks were completed successfully.
