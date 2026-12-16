# Lab 19: Data Preprocessing with Scikit-learn - Scaling

## Objectives
- Understand why feature scaling is important in machine learning.
- Apply StandardScaler to numerical features.
- Compare original and scaled data.
- Verify scaled means and standard deviations.

## Environment
- Python 3.12.3
- NumPy 1.26.4
- Pandas 2.2.2
- Scikit-learn 1.5.1
- Matplotlib 3.9.2

## Tasks Completed

1. Imported NumPy, Pandas, Matplotlib, and StandardScaler.
2. Created a DataFrame containing Feature1 and Feature2.
3. Applied StandardScaler using fit_transform().
4. Created a new DataFrame containing scaled values.
5. Compared original and scaled descriptive statistics.
6. Verified that scaled feature means are approximately zero and population standard deviations are approximately one.
7. Generated visual comparisons of original and scaled data.

## Files
- `scale.py` — Complete scaling implementation.
- `original.png` — Original feature values chart.
- `scaled.png` — Scaled feature values chart.
- `evidence/scale_output.txt` — Program output.
- `evidence/verification.txt` — Verification record.

## Verification
All assertions passed. The scaled features have means approximately equal to zero and population standard deviations equal to one.

**Result: ALL TASKS PASSED**

## Conclusion
StandardScaler standardizes numerical features, helping machine learning algorithms work with features on comparable scales.
