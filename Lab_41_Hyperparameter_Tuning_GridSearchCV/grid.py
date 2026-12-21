import matplotlib
matplotlib.use("Agg")
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.svm import SVC

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = SVC()
param_grid = {
    "C": [0.1, 1, 10, 100],
    "gamma": [1, 0.1, 0.01, 0.001],
    "kernel": ["linear", "rbf"]
}

grid_search = GridSearchCV(
    estimator=model, param_grid=param_grid,
    cv=5, scoring="accuracy", verbose=1, n_jobs=-1
)
grid_search.fit(X_train, y_train)

print("Best Parameters:", grid_search.best_params_)
print(f"Best Cross-Validation Accuracy: {grid_search.best_score_:.2f}")

results = pd.DataFrame(grid_search.cv_results_)
top5 = results.sort_values("rank_test_score").head(5)
print(top5[["params", "mean_test_score", "std_test_score", "rank_test_score"]].to_string(index=False))

best_model = grid_search.best_estimator_
print(f"Test Set Accuracy: {best_model.score(X_test, y_test):.2f}")
