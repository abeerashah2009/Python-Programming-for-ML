# Lab 36: Introduction to Data Pipelines using scikit-learn

## Objectives
- Understand machine learning data pipelines.
- Handle missing values using mean imputation.
- Standardize features using StandardScaler.
- Integrate preprocessing with Logistic Regression.
- Evaluate the model using 5-fold cross-validation.

## Environment
- Python 3.12.3
- scikit-learn
- NumPy
- pandas
- SciPy

## Tasks Completed

### Task 1: Data Preprocessing Pipeline
- Loaded the Iris dataset.
- Injected missing values using a fixed random seed.
- Detected 55 missing values.
- Applied `SimpleImputer(strategy="mean")`.
- Applied `StandardScaler()`.

### Task 2: Model Pipeline
- Integrated preprocessing and Logistic Regression.
- Used `LogisticRegression(max_iter=200)`.
- Split the dataset into training and testing sets.

### Task 3: Model Evaluation
- Performed 5-fold cross-validation.
- Trained and evaluated the complete pipeline.
- Generated a classification report.

## Results

- Missing values detected: **55**
- Mean cross-validation score: **0.92**
- Test set accuracy: **0.97**
- Python compilation: **Passed**
- Final validation: **ALL DATA PIPELINE TASKS PASSED**

## Project Files

- `pipeline.py` — Complete pipeline implementation.
- `requirements.txt` — Python dependencies.
- `evidence/pipeline_output.txt` — Execution output.
- `evidence/environment.txt` — Environment details.
- `.gitignore` — Excludes virtual environments and cache files.

## Run

```bash
pip install -r requirements.txt
python pipeline.py
```

## Conclusion

Successfully implemented and evaluated a scikit-learn machine learning pipeline with missing-value imputation, feature scaling, Logistic Regression, and 5-fold cross-validation.
