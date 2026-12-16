# Lab 15: Exploratory Data Analysis with Pandas

## Objectives
- Explore dataset structure and summary statistics.
- Identify and handle missing values.
- Analyze correlations and patterns.
- Visualize distributions using Pandas and Matplotlib.

## Environment
- Ubuntu 24.04
- Python 3.12.3
- Pandas 2.2.3
- Matplotlib 3.9.2
- Seaborn 0.13.2
- Scikit-learn 1.5.2

## Tasks Completed
1. Generated the Iris dataset using Scikit-learn.
2. Loaded the CSV dataset with Pandas.
3. Examined data using `head()`, `info()` and `describe()`.
4. Identified missing values using `isnull().sum()`.
5. Filled missing numerical values using column means.
6. Generated a numerical correlation matrix.
7. Created a histogram of petal length.
8. Created box plots for sepal length and petal length.
9. Saved visualizations as PNG files.

## Results
- Dataset: 150 rows and 5 columns.
- Missing values identified: 5.
- Missing values after cleaning: 0.
- Correlation matrix: 5 × 5.
- Histogram and box plot successfully generated.

## Files
- `make_data.py` — Dataset generation.
- `iris.csv` — Iris dataset.
- `eda.py` — EDA analysis script.
- `hist.png` — Histogram.
- `box.png` — Box plot.
- `evidence/eda_output.txt` — Execution output.
- `evidence/verification.txt` — Verification results.

## Verification
All automated checks passed and both visualizations were saved successfully.

**Status: Completed and verified.**
