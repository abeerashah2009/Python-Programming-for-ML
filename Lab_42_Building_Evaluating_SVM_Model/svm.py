import numpy as np
import pandas as pd
from sklearn import datasets
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# Task 1: Load and prepare Iris dataset
iris = datasets.load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Task 2: Train and evaluate RBF SVM
svm_model = SVC(kernel="rbf", C=1.0, gamma="scale")
svm_model.fit(X_train, y_train)
y_pred = svm_model.predict(X_test)

print("RBF confusion matrix:")
print(confusion_matrix(y_test, y_pred))
print("RBF accuracy:", round(accuracy_score(y_test, y_pred), 3))
print(classification_report(y_test, y_pred))

# Task 3.1: Compare kernels
for kernel in ["linear", "poly", "sigmoid"]:
    model = SVC(kernel=kernel, C=1.0, gamma="scale")
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"{kernel} kernel accuracy:", round(accuracy_score(y_test, pred), 3))
    print(classification_report(y_test, pred))

# Task 3.2: Tune RBF parameters
grid = GridSearchCV(
    SVC(kernel="rbf"),
    {"C": [0.1, 1, 10, 100], "gamma": [0.001, 0.01, 0.1, 1]},
    cv=5
)
grid.fit(X_train, y_train)

print("Best parameters:", grid.best_params_)
print("Tuned RBF test accuracy:",
      round(accuracy_score(y_test, grid.predict(X_test)), 3))
