import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 244
day = rng.choice(['Thur', 'Fri', 'Sat', 'Sun'], size=n,
                 p=[0.25, 0.08, 0.36, 0.31])
base = {'Thur': 17, 'Fri': 17, 'Sat': 20, 'Sun': 21}
total_bill = np.round([max(3.0, rng.normal(base[d], 8)) for d in day], 2)
tip = np.round(total_bill * rng.uniform(0.08, 0.2, size=n), 2)

df = pd.DataFrame({
    'total_bill': total_bill,
    'tip': tip,
    'sex': rng.choice(['Male', 'Female'], size=n),
    'smoker': rng.choice(['Yes', 'No'], size=n),
    'day': day,
    'time': np.where(np.isin(day, ['Sat', 'Sun']), 'Dinner', 'Lunch'),
    'size': rng.integers(1, 7, size=n),
})
df.to_csv('tips.csv', index=False)
print('Dataset created:', df.shape)
