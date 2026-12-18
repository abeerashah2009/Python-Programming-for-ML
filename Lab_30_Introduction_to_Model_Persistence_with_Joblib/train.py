import numpy as np
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load Iris dataset
data = load_iris()
X, y = data.data, data.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Random Forest model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

print("Training accuracy:", model.score(X_train, y_train))

# Save trained model
joblib.dump(model, "random_forest_model.joblib")
print("Model saved successfully!")

print("Model file size:", round(
    __import__("os").path.getsize("random_forest_model.joblib") / 1024, 2
), "KB")
