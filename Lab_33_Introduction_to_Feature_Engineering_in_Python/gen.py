import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 200

feature1 = rng.normal(10, 2, n)
feature2 = rng.normal(5, 1, n)
existing_feature = rng.uniform(1, 10, n)
target = (
    0.5 * existing_feature ** 2
    + 0.8 * feature1 * feature2
    + rng.normal(0, 2, n)
)

pd.DataFrame({
    "feature1": feature1,
    "feature2": feature2,
    "existing_feature": existing_feature,
    "target": target,
}).round(4).to_csv("sample_data.csv", index=False)

print("Dataset generated successfully:", n, "rows")
