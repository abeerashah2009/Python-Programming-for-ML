# Lab 50: Final Project — End-to-End ML Workflow in Python

## Objectives
- Understand the complete machine learning pipeline.
- Load and clean a dataset.
- Perform feature preprocessing and engineering.
- Train a Logistic Regression classifier.
- Evaluate model performance using accuracy and a confusion matrix.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- scikit-learn: 1.5.2
- pandas: 2.2.3
- seaborn: 0.13.2
- matplotlib: 3.9.2

## Dataset and Problem Definition
Used the Iris dataset bundled with scikit-learn.

- Samples: 150
- Features: 4
- Classes: setosa, versicolor, virginica
- Objective: Predict the Iris species using flower measurements.

## Data Cleaning
- Checked missing values across all columns.
- Missing values found: 0.
- Duplicate rows found: 1.
- Removed duplicate row.
- Final dataset: 149 rows.

## Feature Engineering and Model Training
- Split dataset into 80% training and 20% testing.
- Used `random_state=42`.
- Applied `StandardScaler` inside a scikit-learn Pipeline to prevent data leakage.
- Trained Logistic Regression with `max_iter=200`.

## Model Evaluation
- Training samples: 119
- Testing samples: 30
- Accuracy: **1.0000 (100%)**
- Correct predictions: 30 out of 30.

### Confusion Matrix

```text
[[10  0  0]
 [ 0  9  0]
 [ 0  0 11]]
```

All test samples were classified correctly across the three Iris species.

## Visualization
Generated and saved the confusion matrix heatmap as `cm.png` using Matplotlib and Seaborn. The chart was saved to a file because the environment has no graphical display.

## Conclusion
Successfully implemented an end-to-end machine learning workflow, including dataset selection, data cleaning, preprocessing, model training, evaluation, and visualization.

## Evidence
- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `workflow.py`
- `run.log`
- `cm.png`
