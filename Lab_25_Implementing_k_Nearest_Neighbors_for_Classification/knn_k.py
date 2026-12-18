import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

accuracies = []

for k in range(1, 11):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    accuracies.append(accuracy)
    print(f"Accuracy with k={k}: {accuracy:.4f}")

plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), accuracies, marker="o")
plt.xlabel("k value")
plt.ylabel("Accuracy")
plt.title("k-NN Varying k Performance")
plt.xticks(range(1, 11))
plt.grid(True)
plt.tight_layout()
plt.savefig("knn_k.png", dpi=120)
plt.close()

print("Best k:", accuracies.index(max(accuracies)) + 1)
print("Best accuracy:", round(max(accuracies), 4))

assert len(accuracies) == 10
assert all(0 <= score <= 1 for score in accuracies)
print("TASK 3 PASSED")
print("ALL LAB TASKS PASSED")
