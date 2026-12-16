from sklearn.datasets import load_iris

df = load_iris(as_frame=True).frame
df.loc[[5, 20, 40], "sepal length (cm)"] = None
df.loc[[10, 60], "petal width (cm)"] = None
df.to_csv("iris.csv", index=False)
print("Dataset created:", df.shape)
