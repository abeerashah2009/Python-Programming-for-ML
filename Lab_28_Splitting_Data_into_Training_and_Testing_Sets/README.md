# Lab 28: Splitting Data into Training and Testing Sets

## Objectives
- Understand training and testing datasets.
- Use train_test_split from scikit-learn.
- Compare different dataset split ratios.
- Validate stratification and reproducibility.

## Environment
- Python 3.12.3
- NumPy 2.1.3
- Pandas 2.2.3
- Scikit-learn 1.5.2

## Dataset
Used the built-in Iris dataset:
- 150 samples
- 4 features
- 3 classes

## Tasks Completed

### Task 1: Train-Test Split
Used train_test_split with test_size=0.2 and random_state=42.

Results:
- Training shape: (120, 4)
- Testing shape: (30, 4)

### Task 2: Training vs Testing
- Training data is used to fit a machine learning model.
- Testing data evaluates performance on unseen data.
- Total rows verified: 150
- Overlapping indices: 0

### Task 3: Split Ratios

| Split | Training | Testing |
|---|---:|---:|
| 90/10 | 135 | 15 |
| 80/20 | 120 | 30 |
| 70/30 | 105 | 45 |

### Stratification
Without stratification: [10, 9, 11]

With stratification: [10, 10, 10]

Stratification preserves class distribution in the split.

## Validation
- Python syntax check passed.
- Dataset dimensions verified.
- No overlapping indices.
- Split ratios verified.
- Stratified class counts verified.
- ALL LAB TASKS PASSED.

## Evidence
See the evidence directory for execution output.
