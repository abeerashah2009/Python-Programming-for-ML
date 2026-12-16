

# Lab 17: Data Visualization with Matplotlib — Histograms and Scatter Plots

## Objectives
- Create and customize histograms using Matplotlib.
- Create scatter plots to visualize relationships between variables.
- Annotate important data points for clearer presentation.

## Environment
- Python 3.12.3
- Matplotlib 3.9.2
- NumPy 2.0.1
- Pandas 2.2.2
- Ubuntu 24.04
- Virtual environment: `.venv`

## Tasks Completed

### Task 1: Histogram
- Generated 1,000 reproducible normally distributed values.
- Created a histogram using 30 bins.
- Customized transparency and color.
- Saved the figure as `hist.png`.

### Task 2: Scatter Plot
- Generated reproducible `x` and `y` datasets.
- Created a scatter plot with red circular markers.
- Calculated the Pearson correlation coefficient.
- Correlation result: **0.950**
- Saved the figure as `scatter.png`.

### Task 3: Annotated Scatter Plot
- Created a scatter plot with green cross markers.
- Highlighted a selected data point using `plt.annotate()`.
- Added an arrow and annotation label.
- Saved the figure as `annotated.png`.

## Output Files
- `plots.py` — complete Python script.
- `hist.png` — histogram.
- `scatter.png` — scatter plot.
- `annotated.png` — annotated scatter plot.
- `evidence/plots_output.txt` — execution output.
- `evidence/verification.txt` — verification record.

## Verification
- All three plots generated successfully.
- All PNG files verified at 1000 × 600 resolution.
- Correlation assertion passed (`r > 0.9`).
- Python syntax compilation passed.
- Final output: `ALL TASKS PASSED`.

## Conclusion
This lab demonstrated how to visualize data distributions with histograms, explore relationships with scatter plots, and highlight important data points using annotations.
