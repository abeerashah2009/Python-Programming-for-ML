# Lab 41: Hyperparameter Tuning using GridSearchCV

## Objective
Optimize an SVC machine learning model using GridSearchCV and cross-validation.

## Environment
- Python 3.12
- Scikit-learn 1.5.2
- NumPy, Pandas and Matplotlib

## Task 1: Dataset and Parameter Grid
- Loaded the Iris dataset.
- Split data into 80% training and 20% testing.
- Selected Support Vector Classifier (SVC).
- Defined 32 hyperparameter combinations using C, gamma and kernel.

## Task 2: GridSearchCV
- Configured 5-fold cross-validation.
- Used accuracy as the scoring metric.
- Evaluated 160 model fits.
- Selected the best estimator.

## Task 3: Evaluation
- Printed the best parameters.
- Reported best cross-validation accuracy.
- Displayed the top five parameter combinations.
- Evaluated the best model on held-out test data.

## Results
See `evidence/task-results.txt` for actual results.

## Project Files
- `grid.py` — Complete GridSearchCV implementation.
- `evidence/` — Execution and environment evidence.

## Run
```bash
source ~/lab-venv/bin/activate
python grid.py
```

## Conclusion
GridSearchCV systematically evaluates hyperparameter combinations using cross-validation and selects the best-performing SVC configuration.
