# Lab 39: Introduction to Ensemble Methods — Boosting with Python

## Overview
This lab demonstrates ensemble learning using the Iris dataset and compares three machine learning techniques: AdaBoost, Bagging, and Stacking.

## Objectives
- Load and prepare the Iris dataset.
- Split data into training and testing sets.
- Train an AdaBoost classifier.
- Compare AdaBoost with Bagging.
- Build a Stacking classifier using a Logistic Regression meta-model.
- Evaluate model accuracy.

## Environment
- Python 3.12.3
- NumPy 2.1.3
- Pandas 2.2.3
- Scikit-learn 1.5.2
- Matplotlib 3.9.2

## Tasks Completed

### Task 1: Dataset Preparation
- Loaded the Iris dataset using Scikit-learn.
- Identified four input features and three classes.
- Split the dataset into 70% training and 30% testing data.
- Used `random_state=42` for reproducibility.

### Task 2: AdaBoost Classification
- Implemented `AdaBoostClassifier`.
- Configured 50 estimators and the SAMME algorithm.
- Trained and evaluated the model.

### Task 3: Bagging and Stacking
- Implemented `BaggingClassifier` with 50 estimators.
- Implemented `StackingClassifier` using Bagging and AdaBoost base estimators.
- Used Logistic Regression as the final estimator.
- Evaluated all models using accuracy score.

## Results

| Model | Accuracy |
|---|---:|
| AdaBoost | 1.00 |
| Bagging | 1.00 |
| Stacking | 1.00 |

All three models achieved 100% accuracy on this test split.

## Project Files
- `boost.py` — Complete implementation of all three models.
- `evidence/task-results.txt` — Verified execution results.
- `README.md` — Lab documentation.

## How to Run

Activate the virtual environment and run:

```bash
source ~/mlenv/bin/activate
python boost.py
```

## Conclusion
This lab demonstrated how ensemble methods combine multiple learners to improve classification performance. AdaBoost trains learners sequentially, Bagging uses multiple independently trained estimators, and Stacking combines predictions through a final estimator.
