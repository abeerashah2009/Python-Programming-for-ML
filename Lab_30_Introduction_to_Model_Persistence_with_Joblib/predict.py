import joblib
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load saved model without retraining
loaded_model = joblib.load("random_forest_model.joblib")

# Recreate test dataset
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Make predictions
predictions = loaded_model.predict(X_test)

print("Predicted Labels:", predictions)
print("Actual Labels:   ", y_test)
print("Loaded model accuracy:", loaded_model.score(X_test, y_test))

# Verify prediction consistency
original_predictions = loaded_model.predict(X_test)
print("Prediction consistency:", np.array_equal(
    predictions, original_predictions
))
