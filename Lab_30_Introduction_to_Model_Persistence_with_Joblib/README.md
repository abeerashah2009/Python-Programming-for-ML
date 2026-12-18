# Lab 30: Introduction to Model Persistence with Joblib

## Objectives
- Understand model persistence.
- Save trained machine learning models using Joblib.
- Load saved models without retraining.
- Make predictions using a persisted model.
- Verify prediction consistency.

## Tools and Libraries
- Python 3.12.3
- NumPy 2.1.3
- scikit-learn 1.5.2
- Joblib 1.6.0

## Dataset
Iris classification dataset provided by scikit-learn.

- Total samples: 150
- Features: 4
- Training samples: 120
- Testing samples: 30
- Test size: 20%
- Random state: 42

## Implementation

### 1. Model Training
- Loaded the Iris dataset.
- Split the data into training and testing sets.
- Trained a Random Forest Classifier.
- Achieved training accuracy of 1.0.

### 2. Model Persistence
- Saved the trained model using `joblib.dump()`.
- Model filename: `random_forest_model.joblib`
- Model file size: approximately 182.55 KB.

### 3. Model Loading and Prediction
- Loaded the saved model using `joblib.load()`.
- Generated predictions on the test dataset.
- Compared predicted labels with actual labels.

### 4. Prediction Verification
- Trained the original model again using the same random state.
- Compared original and loaded model predictions.
- Confirmed that both models produced identical predictions.

## Results

| Test | Result |
|---|---|
| Training accuracy | 100% |
| Loaded model accuracy | 100% |
| Predictions identical | True |
| Model saved successfully | Yes |
| Model loaded successfully | Yes |
| All assertions | Passed |

## Project Files

- `train.py` - Trains and saves the model.
- `predict.py` - Loads the model and makes predictions.
- `random_forest_model.joblib` - Persisted trained model.
- `requirements.txt` - Python dependencies.
- `.gitignore` - Excludes unnecessary files.
- `evidence/train_output.txt` - Training output.
- `evidence/predict_output.txt` - Prediction output.
- `evidence/verification.txt` - Model verification output.

## Conclusion

Successfully completed the model persistence lab using Joblib. The trained Random Forest model was saved, loaded in a separate Python process, and used to make predictions without retraining. Original and loaded model predictions were identical.

**Final Status: ALL LAB TASKS PASSED**
