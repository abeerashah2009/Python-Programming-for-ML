# Lab 23: Introduction to Logistic Regression for Classification

## Objectives

- Understand Logistic Regression for binary classification.
- Load and prepare a classification dataset.
- Train a Logistic Regression model.
- Generate predictions and class probabilities.
- Evaluate model performance using accuracy.

## Prerequisites

- Python 3.12.3
- NumPy
- Pandas
- Scikit-learn 1.5.2
- Matplotlib

## Project Structure

```text
Lab_23_Introduction_to_Logistic_Regression_for_Classification/
├── logreg.py
├── README.md
├── .gitignore
└── evidence/
    ├── logreg_output.txt
    └── verification.txt
```

## Tasks Completed

### Task 1: Load a Binary Classification Dataset

- Loaded the Iris dataset from scikit-learn.
- Selected classes 0 and 1.
- Prepared 100 samples with 4 features.

### Task 2: Train a Logistic Regression Model

- Split the dataset into training and testing sets.
- Used 80 samples for training and 20 for testing.
- Trained Logistic Regression using the liblinear solver.
- Displayed model coefficients and intercept.

### Task 3: Evaluate Model Accuracy

- Generated predictions for test data.
- Calculated class probabilities for two test samples.
- Verified that each probability row sums to 1.
- Calculated classification accuracy.

## Results

| Evaluation | Result |
|---|---:|
| Total samples | 100 |
| Features | 4 |
| Training samples | 80 |
| Testing samples | 20 |
| Model accuracy | 1.00 |
| Probability validation | PASS |

## Verification

- Dataset loading: PASS
- Binary class selection: PASS
- Model training: PASS
- Predictions: PASS
- Probability validation: PASS
- Accuracy calculation: PASS
- Python compilation: PASS
- Automated checks: PASS

## Conclusion

This lab demonstrated binary classification using Logistic Regression and the Iris dataset. The model achieved an accuracy of 1.00 on the test dataset. It also demonstrated how to generate class probabilities and evaluate classification performance.

**Status: All Lab 23 tasks completed successfully.**
