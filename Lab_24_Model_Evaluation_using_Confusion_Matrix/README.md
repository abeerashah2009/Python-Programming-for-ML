# Lab 24: Model Evaluation using Confusion Matrix

## Lab Objectives
- Understand model evaluation using a confusion matrix.
- Load and explore the Iris dataset.
- Split data into training and testing sets.
- Train a Random Forest classifier.
- Calculate TP, FP, FN, and TN.
- Calculate accuracy, precision, recall, and F1-score.
- Compare manual calculations with Scikit-learn.

## Requirements
- Python 3.12.3
- NumPy 1.26.4
- Pandas 2.2.2
- Scikit-learn 1.5.2
- Matplotlib 3.9.2
- Seaborn 0.13.2

## Dataset
The Iris dataset contains 150 samples and three flower classes.

Dataset split:
- Training samples: 105
- Testing samples: 45
- Test size: 30%
- Random state: 42

## Model Training
RandomForestClassifier was used with:
- n_estimators = 100
- random_state = 42

## Confusion Matrix
The model produced this confusion matrix:

    [[19  0  0]
     [ 0 13  0]
     [ 0  0 13]]

## Evaluation Results
- Accuracy: 1.00
- Precision: 1.00
- Recall: 1.00
- F1 Score: 1.00
- Manual and Scikit-learn comparison: True

## Evidence
- cm_lab.py: Complete Python implementation.
- cm.png: Confusion matrix heatmap.
- evidence/output.txt: Execution output.
- evidence/environment.txt: Python and library versions.

## Verification
- Python compilation successful.
- Confusion matrix generated successfully.
- All evaluation checks passed.
- Manual metrics matched Scikit-learn metrics.

## Conclusion
The Random Forest model correctly classified all 45 test samples. All evaluation metrics were 1.00, and manual calculations matched Scikit-learn results.
