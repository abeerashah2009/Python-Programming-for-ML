import pandas as pd
from sklearn.pipeline import Pipeline
from my_transformer import MyCustomTransformer

data = {
    "feature1": [10, 20, 30],
    "feature2": [1, 2, 3]
}
X = pd.DataFrame(data)

my_pipeline = Pipeline(steps=[
    ("custom_transform", MyCustomTransformer(parameter=5)),
])

if __name__ == "__main__":
    transformed_data = my_pipeline.fit_transform(X)
    print(transformed_data)
    print(transformed_data.shape)

    assert transformed_data.shape == (3, 2)
    assert transformed_data.tolist() == [
        [15.0, 6.0],
        [25.0, 7.0],
        [35.0, 8.0]
    ]
    assert X["feature1"].tolist() == [10, 20, 30]

    my_pipeline.set_output(transform="pandas")
    print(my_pipeline.fit_transform(X))
    print("All assertions passed")
