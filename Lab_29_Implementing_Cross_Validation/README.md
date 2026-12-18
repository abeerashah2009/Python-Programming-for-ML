# Lab 29: Implementing Cross-Validation in Scikit-learn

## Objectives
- Understand cross-validation.
- Implement 5-fold cross-validation.
- Evaluate model accuracy across folds.
- Interpret average accuracy and standard deviation.

## Environment
- Python 3.12.3
- NumPy 2.5.5
- Pandas 3.1.2
- Scikit-learn 1.5.2
- Matplotlib 3.11.2

## Dataset
Iris dataset:
- 150 samples
- 4 features
- 3 classes

## Task 1: Implement K-Fold Cross-Validation
- Used KFold with 5 splits.
- Enabled shuffle=True.
- Set random_state=42.
- Trained Logistic Regression with max_iter=500 and solver=newton-cg.

Fold accuracies:

`[1.0, 1.0, 0.9333, 0.9667, 0.9667]`

## Task 2: Evaluate Performance
Average accuracy: **0.9733 (97.33%)**

Standard deviation: **0.0249**

The manual K-Fold results matched the built-in cross_val_score results.

## Task 3: Interpretation
- Cross-validation evaluates a model across multiple data subsets.
- Average accuracy estimates overall model performance.
- A low standard deviation indicates consistent performance across folds.
- Cross-validation can help compare models and tune hyperparameters.

## Validation
- All five folds completed.
- Manual and built-in scores matched.
- Python syntax check passed.
- No execution warnings.
- ALL LAB TASKS PASSED.

## Evidence
The evidence directory contains the execution output.
