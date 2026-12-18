# Lab 33: Introduction to Feature Engineering in Python

## Objectives
- Understand feature engineering.
- Identify useful patterns in datasets.
- Create new features using mathematical transformations.
- Evaluate feature relevance using correlation and Random Forest.

## Environment
- Python 3.12.3
- NumPy 2.1.3
- Pandas 2.2.3
- Scikit-learn 1.5.2
- Matplotlib 3.9.2
- Seaborn 0.13.2

## Tasks Completed

### Task 1: Dataset Exploration
- Generated a reproducible dataset with 200 rows and 4 original columns.
- Loaded data using Pandas.
- Inspected the first five rows.
- Generated `pair.png` to visualize relationships.

### Task 2: Feature Creation
Created four engineered features:
- `feature_square`: Square transformation.
- `feature_log`: Logarithmic transformation using `log1p`.
- `feature_sqrt`: Square-root transformation.
- `feature_interaction`: Product of feature1 and feature2.

### Task 3: Feature Relevance
- Calculated the correlation matrix.
- Saved the correlation heatmap as `corr.png`.
- Trained a Random Forest Regressor.
- Calculated and sorted feature importance.

## Results
- Dataset shape: 200 rows × 4 original columns.
- Engineered features: 4.
- Model features evaluated: 7.
- Highest Random Forest importance: `feature_interaction`.
- Feature importance values sum to 1.0.
- All assertions passed.

## Files
- `gen.py` — Dataset generation.
- `sample_data.csv` — Generated dataset.
- `fe.py` — Complete feature engineering implementation.
- `pair.png` — Pairplot visualization.
- `corr.png` — Correlation heatmap.
- `requirements.txt` — Python dependencies.
- `evidence/` — Execution output and environment details.

## Execution

```bash
python3 gen.py
python3 fe.py
```

## Final Result
**ALL FEATURE ENGINEERING TASKS PASSED**
