from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
predictions = knn.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print(f"Accuracy with k=3: {accuracy:.4f}")

assert len(y_test) == 30
assert accuracy >= 0.90
print("TASK 2 PASSED")
