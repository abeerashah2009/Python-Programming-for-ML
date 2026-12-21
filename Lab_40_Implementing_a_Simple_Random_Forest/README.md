# Lab 40: Implementing a Simple Random Forest Model

## Objective
Train and evaluate a Random Forest classifier using Python and explore feature importance.

## Environment
- Python 3
- Scikit-learn 1.5.2
- Seaborn 0.13.2
- NumPy, Pandas and Matplotlib

## Task 1: Dataset and Model Training
- Loaded the Iris dataset from Scikit-learn.
- Dataset contains 150 samples and 4 features.
- Split data into 70% training and 30% testing.
- Trained RandomForestClassifier with 100 estimators and random_state=42.

## Task 2: Model Evaluation
- Generated predictions on test data.
- Evaluated accuracy, classification report and confusion matrix.

## Task 3: Feature Importance
- Extracted feature importance scores.
- Sorted features by importance.
- Created a horizontal bar chart using Seaborn.
- Saved visualization as `importances.png`.

## Results
See `evidence/task-results.txt` for actual model metrics and feature importance values.

## Project Files
- `rf_lab.py` — Random Forest implementation.
- `importances.png` — Feature importance chart.
- `evidence/` — Execution and environment evidence.

## Run
```bash
source ~/lab-venv/bin/activate
python rf_lab.py
```

## Conclusion
Successfully trained and evaluated a Random Forest model and visualized the contribution of each input feature.
