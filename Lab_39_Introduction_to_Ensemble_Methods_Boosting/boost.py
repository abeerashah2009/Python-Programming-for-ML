import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import AdaBoostClassifier, BaggingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

iris = load_iris()
X, y = iris.data, iris.target
print("Features:", iris.feature_names)
print("Number of classes:", len(np.unique(y)))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

boost = AdaBoostClassifier(n_estimators=50, algorithm="SAMME", random_state=42)
boost.fit(X_train, y_train)
print("AdaBoost accuracy:", accuracy_score(y_test, boost.predict(X_test)))

bag = BaggingClassifier(n_estimators=50, random_state=42)
bag.fit(X_train, y_train)
print("Bagging accuracy:", accuracy_score(y_test, bag.predict(X_test)))

stack = StackingClassifier(
    estimators=[
        ("bagging", BaggingClassifier(n_estimators=10, random_state=42)),
        ("boosting", AdaBoostClassifier(n_estimators=10, algorithm="SAMME", random_state=42))
    ],
    final_estimator=LogisticRegression(max_iter=200, solver="liblinear")
)
stack.fit(X_train, y_train)
print("Stacking accuracy:", accuracy_score(y_test, stack.predict(X_test)))
