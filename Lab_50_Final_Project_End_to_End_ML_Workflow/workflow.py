import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Task 1: load the bundled Iris dataset
data = load_iris()
X, y = data.data, data.target
print("Samples:", X.shape[0], "Features:", X.shape[1])
print("Classes:", list(data.target_names))

# Task 2.1: data cleaning
df = pd.DataFrame(X, columns=data.feature_names)
df["target"] = y

print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
print("Rows after removing duplicates:", len(df))

X = df[data.feature_names]
y = df["target"]

# Task 2.2 and 2.3: split, scale and train
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression(max_iter=200)),
])

model.fit(X_train, y_train)
print("Training completed successfully.")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Task 3: evaluation and presentation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f}")

cm = confusion_matrix(y_test, y_pred)
print("Confusion matrix (rows=actual, columns=predicted):")
print(cm)

sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names
)
plt.ylabel("Actual")
plt.xlabel("Predicted")
plt.title("Confusion Matrix")
plt.tight_layout()
plt.savefig("cm.png")
print("Saved cm.png")
