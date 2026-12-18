# Lab 22: Evaluating Regression Models

## Objectives

- Understand how to evaluate regression models.
- Learn to calculate Mean Squared Error (MSE).
- Learn to calculate Root Mean Squared Error (RMSE).
- Understand the R-squared (R²) score.
- Visualize actual and predicted values.

## Prerequisites

- Python 3
- NumPy
- Matplotlib
- Scikit-learn
- Basic knowledge of linear regression

## Tasks Completed

### Task 1: Generate Dataset

Generated a regression dataset using `make_regression()` with 500 samples and 5 features.

### Task 2: Split Dataset

Split the dataset into training and testing sets using an 80/20 ratio.

- Training samples: 400
- Testing samples: 100

### Task 3: Train Regression Model

Created and trained a Linear Regression model using Scikit-learn.

### Task 4: Make Predictions

Used the trained model to predict target values for the test dataset.

### Task 5: Evaluate Model

Calculated the following evaluation metrics:

- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

### Task 6: Visualize Results

Created an actual-versus-predicted scatter plot and saved it as `pred.png`.

## Results

| Metric | Result |
|---|---:|
| MSE | 106.33 |
| RMSE | 10.31 |
| R² Score | 0.9911 |

## Project Files

- `evaluate.py` — Regression evaluation implementation.
- `pred.png` — Actual versus predicted visualization.
- `evidence/evaluate_output.txt` — Program execution output.
- `evidence/verification.txt` — Verification results.

## Verification

All six tasks were implemented and tested successfully.

- Python syntax compilation passed.
- Automated assertions passed.
- Visualization generated successfully.
- Final output: `ALL CHECKS PASSED`.

## Conclusion

This lab demonstrated how to evaluate a regression model using MSE, RMSE, and R². The actual-versus-predicted plot provided a visual comparison of model predictions and actual values.
