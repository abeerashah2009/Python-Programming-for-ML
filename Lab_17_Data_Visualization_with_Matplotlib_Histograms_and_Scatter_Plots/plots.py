import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(42)

# Task 1: Histogram
data = rng.normal(0, 1, 1000)
plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, alpha=0.3, color='orange')
plt.title('Histogram of Normally Distributed Data')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True)
plt.savefig('hist.png', dpi=100)
plt.close()

# Task 2: Scatter Plot
x = rng.random(100)
y = x + rng.normal(0, 0.1, 100)
plt.figure(figsize=(10, 6))
plt.scatter(x, y, c='red', marker='o', alpha=0.5)
plt.title('Scatter Plot of Random Data')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')
plt.grid(True)
plt.savefig('scatter.png', dpi=100)
plt.close()

r = np.corrcoef(x, y)[0, 1]
print(f'correlation = {r:.3f}')
assert r > 0.9

# Task 3: Annotated Scatter Plot
plt.figure(figsize=(10, 6))
plt.scatter(x, y, c='green', marker='x')
plt.title('Annotated Scatter Plot')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')
index = 10
plt.annotate('Special Point', xy=(x[index], y[index]),
             xytext=(x[index]+0.1, y[index]-0.1),
             arrowprops=dict(facecolor='black', shrink=0.05))
plt.grid(True)
plt.savefig('annotated.png', dpi=100)
plt.close()

print('ALL TASKS PASSED')
