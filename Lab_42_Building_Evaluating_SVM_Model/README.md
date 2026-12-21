# Lab 42: Building and Evaluating a Support Vector Machine Model

## Objective
Build and evaluate Support Vector Machine (SVM) classifiers using scikit-learn and compare different kernel functions.

## Environment
- Python 3.12.3
- Scikit-learn 1.5.2
- NumPy 2.1.2
- Pandas 2.2.3
- Matplotlib 3.9.2

## Task 1: Train an SVM Model
- Loaded the Iris dataset.
- Split data into 70% training and 30% testing.
- Standardized features using StandardScaler.
- Trained an SVC model with the RBF kernel.

## Task 2: Evaluate Performance
- Generated predictions.
- Evaluated the model using a confusion matrix, accuracy, precision, recall, and F1-score.
- RBF test accuracy: 1.00.

## Task 3: Compare and Tune Kernels

| Kernel | Test Accuracy |
|---|---:|
| RBF | 1.000 |
| Linear | 0.978 |
| Polynomial | 0.956 |
| Sigmoid | 0.889 |

GridSearchCV tested different C and gamma values using 5-fold cross-validation.

- Best parameters: C=1, gamma=0.1
- Tuned RBF test accuracy: 1.00

## Project Files
- `svm.py` — SVM training, evaluation, kernel comparison, and parameter tuning.
- `evidence/task-results.txt` — Execution results.
- `evidence/environment-setup.txt` — Python and library versions.

## Run
```bash
source ~/svm-lab/venv/bin/activate
python svm.py
```

## Conclusion
The RBF kernel achieved perfect test accuracy on this Iris dataset split. Kernel comparison demonstrated how kernel selection affects classification performance. GridSearchCV identified suitable RBF parameters.
