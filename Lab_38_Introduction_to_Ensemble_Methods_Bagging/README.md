# Lab 38: Introduction to Ensemble Methods — Bagging with Python

## Objectives
- Understand ensemble learning and Bagging.
- Implement BaggingClassifier using a Decision Tree estimator.
- Train and evaluate a Bagging ensemble.
- Compare Bagging with a single Decision Tree.
- Evaluate both models using 5-fold cross-validation.

## Environment
- Ubuntu 24.04
- Python 3.12
- scikit-learn 1.5.2
- NumPy 2.1.3
- pandas 2.2.3
- matplotlib 3.9.2

## Task 1: Bagging Classifier
Implemented `BaggingClassifier` using:
- Base estimator: `DecisionTreeClassifier`
- Number of estimators: 10
- Random state: 42
- Dataset: Iris

## Task 2: Dataset and Training
- Loaded the Iris dataset from scikit-learn.
- Split data into training and testing sets.
- Used a 70/30 split with random state 42.
- Trained the Bagging ensemble.

## Task 3: Model Comparison

| Evaluation | Result |
|---|---:|
| Bagging Classifier Accuracy | 1.00 |
| Single Decision Tree Accuracy | 1.00 |
| Accuracy Difference | 0.00 |
| 5-fold CV Single Tree | 0.953 |
| 5-fold CV Bagging | 0.953 |

Both models achieved the same accuracy on this Iris dataset. Bagging does not always outperform a single estimator; its benefit is reducing variance and improving robustness.

## Validation
- Prediction lengths verified.
- Both model accuracies checked.
- Five-fold cross-validation completed for both models.
- Python compilation passed.
- All assertions passed.

**Final result:** `ALL BAGGING TASKS PASSED`

## Project Files
- `bagging.py` — Bagging implementation and model comparison.
- `requirements.txt` — Python dependencies.
- `evidence/bagging_output.txt` — Execution results.
- `evidence/environment.txt` — Environment information.
- `.gitignore` — Excludes virtual environments and cache files.

## Run

```bash
pip install -r requirements.txt
python bagging.py
```

## Conclusion
Successfully implemented a Bagging ensemble with scikit-learn and compared its performance with a single Decision Tree using test accuracy and 5-fold cross-validation.
