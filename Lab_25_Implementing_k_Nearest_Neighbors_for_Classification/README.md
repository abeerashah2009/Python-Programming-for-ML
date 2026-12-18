# Lab 25: Implementing k-Nearest Neighbors for Classification

## Objectives
- Understand the k-Nearest Neighbors (k-NN) algorithm.
- Implement k-NN using Scikit-learn.
- Experiment with different k values.
- Evaluate classification accuracy.

## Prerequisites
- Python programming
- Basic classification knowledge
- NumPy
- Pandas
- Scikit-learn
- Matplotlib

## Dataset
The Iris dataset was loaded from Scikit-learn.

- Total samples: 150
- Features: 4
- Target classes: 3
- Dataset shape: (150, 5)

## Task 1: Load Dataset
Loaded the Iris dataset and converted it into a Pandas DataFrame.

The first five rows and dataset shape were displayed successfully.

Result: TASK 1 PASSED

## Task 2: Train k-NN Classifier
- Algorithm: KNeighborsClassifier
- Number of neighbors: 3
- Training samples: 120
- Testing samples: 30
- Test size: 20%
- Random state: 42

Accuracy with k=3: 1.0000 (100%)

Result: TASK 2 PASSED

## Task 3: Experiment with Different k Values

| k Value | Accuracy |
|---|---|
| 1 | 1.0000 |
| 2 | 1.0000 |
| 3 | 1.0000 |
| 4 | 1.0000 |
| 5 | 1.0000 |
| 6 | 1.0000 |
| 7 | 0.9667 |
| 8 | 1.0000 |
| 9 | 1.0000 |
| 10 | 1.0000 |

Best k value: 1

Best accuracy: 1.0000

The accuracy plot was saved as `knn_k.png`.

## Discussion
The experiment shows that the choice of k affects classification performance. In this Iris dataset, most tested k values achieved 100% accuracy. The value k=7 achieved 96.67%.

Small k values can be sensitive to noise, while large k values can make the model less sensitive to local patterns.

## Evidence Files
- `load_data.py` — Dataset loading.
- `knn_k3.py` — Classification with k=3.
- `knn_k.py` — Experiments with k=1 to 10.
- `knn_k.png` — Accuracy comparison plot.
- `evidence/load_data.txt` — Dataset output.
- `evidence/knn_k3.txt` — k=3 evaluation.
- `evidence/knn_experiments.txt` — Experiment results.
- `evidence/environment.txt` — Environment versions.
- `requirements.txt` — Package requirements.

## Conclusion
The k-Nearest Neighbors classifier was successfully implemented using the Iris dataset. Different k values were tested, and their accuracy scores were compared. The k=3 model achieved 100% accuracy on the test dataset.

All three lab tasks passed successfully.
