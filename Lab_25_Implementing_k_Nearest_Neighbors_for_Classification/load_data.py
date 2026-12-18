from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris()
data = pd.DataFrame(iris.data, columns=iris.feature_names)
data["target"] = iris.target

print(data.head())
print("Dataset shape:", data.shape)

assert data.shape == (150, 5)
print("TASK 1 PASSED")
