
import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression

# Task 1: Label Encoding
data = {
    "Category": ["Apple", "Banana", "Cherry", "Apple", "Cherry", "Banana"]
}
df = pd.DataFrame(data)

print("TASK 1: LABEL ENCODING")
label_encoder = LabelEncoder()
df["Category_encoded"] = label_encoder.fit_transform(df["Category"])
print(df)

assert df["Category_encoded"].tolist() == [0, 1, 2, 0, 2, 1]
print("Label encoding passed")

# Task 2: One-Hot Encoding
print("\nTASK 2: ONE-HOT ENCODING")
onehot_encoder = OneHotEncoder(sparse_output=False)
onehot_encoded = onehot_encoder.fit_transform(df[["Category"]])

categories = onehot_encoder.get_feature_names_out(["Category"])
df_onehot = pd.DataFrame(onehot_encoded, columns=categories)
print(df_onehot)

assert list(categories) == [
    "Category_Apple", "Category_Banana", "Category_Cherry"
]
assert onehot_encoded.shape == (6, 3)
assert (onehot_encoded.sum(axis=1) == 1).all()
print("One-hot encoding passed")

# Task 3: Preprocessing Pipeline
print("\nTASK 3: PREPROCESSING PIPELINE")
df["Target"] = [0, 1, 0, 1, 0, 1]

X = df[["Category"]]
y = df["Target"]

categorical_features = ["Category"]
categorical_transformer = OneHotEncoder(sparse_output=False)

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", categorical_transformer, categorical_features)
    ]
)

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

pipeline.fit(X, y)

accuracy = pipeline.score(X, y)
predictions = pipeline.predict(
    pd.DataFrame({"Category": ["Apple", "Banana"]})
)

print("Pipeline trained. Training accuracy:", accuracy)
print("Predictions:", predictions)

assert len(predictions) == 2
assert all(prediction in [0, 1] for prediction in predictions)
assert accuracy >= 0.5

print("\nALL TASKS PASSED")
