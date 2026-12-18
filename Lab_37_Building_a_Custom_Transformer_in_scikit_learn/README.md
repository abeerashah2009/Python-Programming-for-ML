# Lab 37: Building a Custom Transformer in scikit-learn

## Objectives
- Understand custom transformers in scikit-learn.
- Implement a custom transformer using `BaseEstimator` and `TransformerMixin`.
- Implement `fit()`, `transform()`, and `get_feature_names_out()`.
- Integrate the transformer into a scikit-learn Pipeline.
- Verify pandas output support.

## Environment
- Ubuntu 24.04
- Python 3.12
- NumPy 2.1.3
- pandas 2.2.3
- scikit-learn 1.5.2

## Task 1: Custom Transformer
Created `MyCustomTransformer` in `my_transformer.py`.

- Inherits from `BaseEstimator` and `TransformerMixin`.
- `fit()` records input feature names and feature count.
- `fit()` returns `self`.
- `transform()` returns a new NumPy array without modifying the input.
- Adds the configured parameter to each feature.
- `get_feature_names_out()` supports feature names and pandas output.

## Task 2: Fit and Transform
Implemented the transformation using:

`np.asarray(X, dtype=float).copy() + self.parameter`

The transformer uses `parameter=5`.

## Task 3: Pipeline Testing
Created a sample pandas DataFrame and integrated the transformer into a scikit-learn Pipeline.

### Verified Results

Input:
- feature1: 10, 20, 30
- feature2: 1, 2, 3

Transformed output:
```text
[[15.  6.]
 [25.  7.]
 [35.  8.]]
```

- Output shape: `(3, 2)`
- Original input remains unchanged.
- pandas output supported through `set_output(transform="pandas")`.
- Pipeline import and execution verified.
- Python compilation passed.
- All assertions passed.

## Project Files
- `my_transformer.py` — Custom transformer implementation.
- `test_pipeline.py` — Pipeline and validation tests.
- `requirements.txt` — Python dependencies.
- `evidence/pipeline_output.txt` — Test execution output.
- `evidence/environment.txt` — Environment details.
- `.gitignore` — Excludes virtual environments and cache files.

## Run the Lab

```bash
pip install -r requirements.txt
python test_pipeline.py
```

## Conclusion
Successfully implemented a reusable custom scikit-learn transformer and integrated it into a pipeline. Verified transformation values, output shape, input preservation, feature names, and pandas output support.
