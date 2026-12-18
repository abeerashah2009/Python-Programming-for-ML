# Lab 21: Building a Simple Linear Regression Model

## Objectives
- Understand Linear Regression.
- Load and inspect a real-world dataset.
- Split data into training and testing sets.
- Train a Linear Regression model.
- Make predictions and evaluate model performance.
- Visualize actual and predicted values.

## Environment
- Python 3.12.3
- Scikit-learn 1.5.2
- NumPy 2.1.2
- Pandas 2.2.3
- Matplotlib 3.9.2

## Tasks Completed

### Task 1: Load Sample Dataset
- Loaded the California Housing dataset using `fetch_california_housing`.
- Inspected the first five rows and descriptive statistics.
- Checked missing values.
- Verified 20,640 rows and 9 columns.

### Task 2: Split Features and Target
- Used all input columns except `MedHouseVal` as features.
- Used `MedHouseVal` as the target.
- Split data into 80% training and 20% testing.
- Used `random_state=42` for reproducibility.

### Task 3: Train and Evaluate Model
- Trained a `LinearRegression` model.
- Generated predictions for test data.
- Evaluated performance using Mean Squared Error and R-squared.
- Displayed model coefficients and intercept.

### Task 4: Visualize Results
- Created an actual vs predicted scatter plot.
- Added a reference diagonal line.
- Saved the graph as `scatter.png`.

## Files
- `linreg.py` — Complete Linear Regression implementation.
- `scatter.png` — Actual vs predicted visualization.
- `evidence/linreg_output.txt` — Program execution output.
- `evidence/verification.txt` — Verification record.

## Conclusion
A Linear Regression model was successfully trained and evaluated using the California Housing dataset. MSE measures prediction error, while R-squared measures how much variation in the target is explained by the model.

**Result: ALL TASKS PASSED**
