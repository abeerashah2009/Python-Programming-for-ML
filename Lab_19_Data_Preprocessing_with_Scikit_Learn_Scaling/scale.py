import matplotlib
matplotlib.use("Agg")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

print("imports ok")

data = {
    "Feature1": [140, 150, 155, 160, 165],
    "Feature2": [200, 210, 215, 220, 225]
}

df = pd.DataFrame(data)
print("Original Data:\n", df)

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)
scaled_df = pd.DataFrame(scaled_data, columns=df.columns)

print("Scaled Data:\n", scaled_df)

print("Original Statistics:\n", df.describe())
print("Scaled Statistics:\n", scaled_df.describe())
print("Population Standard Deviation:\n", scaled_df.std(ddof=0))

assert abs(scaled_df.mean()).max() < 1e-9
assert np.allclose(scaled_df.std(ddof=0), 1)

print("verification passed")

df.plot(kind="bar", title="Original Data")
plt.tight_layout()
plt.savefig("original.png")
plt.close()

scaled_df.plot(kind="bar", title="Scaled Data")
plt.tight_layout()
plt.savefig("scaled.png")
plt.close()

print("ALL TASKS PASSED")
