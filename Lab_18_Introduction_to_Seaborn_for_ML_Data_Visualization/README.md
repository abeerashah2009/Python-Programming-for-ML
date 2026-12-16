

# Lab 18: Introduction to Seaborn for ML Data Visualization

## Objectives
- Understand Seaborn for statistical data visualization.
- Create box plots and violin plots.
- Customize plot themes, palettes, titles and labels.

## Environment
- Python 3.12.3
- NumPy 2.1.3
- Pandas 2.2.3
- Matplotlib 3.9.2
- Scikit-learn 1.5.2
- Seaborn 0.13.2
- Ubuntu 24.04
- Virtual environment: `.venv`

## Tasks Completed

### Task 1: Install and Import Seaborn
Installed and imported Seaborn, Pandas and Matplotlib in a Python virtual environment. Configured Matplotlib's Agg backend for headless plotting.

### Task 2: Dataset and Statistical Plots
- Generated a reproducible tips-like dataset using NumPy.
- Created `tips.csv` containing 244 rows and 7 columns.
- Loaded the CSV dataset using Pandas.
- Created a box plot of total bill by day.
- Created a violin plot with quartile markers.

### Task 3: Customize Plot Aesthetics
- Applied the Seaborn `whitegrid` theme.
- Applied the `pastel` color palette.
- Added a descriptive title and axis labels.
- Saved the customized box plot.

## Output Files
- `common.py` — shared library imports and plotting configuration.
- `make_tips.py` — dataset generation.
- `tips.csv` — generated dataset.
- `box.py` — box plot script.
- `violin.py` — violin plot script.
- `custom.py` — customized plot script.
- `box.png` — box plot.
- `violin.png` — violin plot.
- `custom.png` — customized box plot.
- `evidence/verification.txt` — verification record.

## Verification
- Dataset shape: 244 × 7.
- All three PNG plots generated successfully.
- Image dimensions: 800 × 600.
- Python compilation passed.
- Final result: ALL TASKS PASSED.

## Conclusion
This lab demonstrated how Seaborn can visualize statistical distributions using box plots and violin plots, and how themes and palettes improve visualization presentation.
