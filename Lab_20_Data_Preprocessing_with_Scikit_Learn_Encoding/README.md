# Lab 20: Data Preprocessing with Scikit-learn - Encoding Categorical Variables

## Objectives
- Understand categorical variable encoding.
- Use LabelEncoder for simple label encoding.
- Apply OneHotEncoder to categorical features.
- Integrate encoding into a Scikit-learn preprocessing pipeline.

## Environment
- Python 3.12.3
- Pandas 2.2.2
- Scikit-learn 1.5.1

## Tasks Completed

### Task 1: LabelEncoder
- Created a DataFrame with Apple, Banana and Cherry.
- Converted categories into integer labels.
- Verified the encoded values.

### Task 2: OneHotEncoder
- Converted categories into three binary columns.
- Used `sparse_output=False`.
- Verified the encoded array shape and values.

### Task 3: Preprocessing Pipeline
- Created a target column.
- Separated input features and target.
- Used ColumnTransformer with OneHotEncoder.
- Built a Pipeline with LogisticRegression.
- Trained the model and generated predictions.

## Files
- `enc.py` — Complete implementation of all three tasks.
- `evidence/encoding_output.txt` — Program execution output.
- `evidence/verification.txt` — Verification record.

## Verification
All three tasks passed their assertions. Python syntax compilation also passed.

**Result: ALL TASKS PASSED**

## Conclusion
Categorical encoding converts text categories into numerical values that machine learning algorithms can process. LabelEncoder is suitable for target labels, while OneHotEncoder is useful for categorical input features. Pipeline and ColumnTransformer combine preprocessing and model training into a consistent workflow.
