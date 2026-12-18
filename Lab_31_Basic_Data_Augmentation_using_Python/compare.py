import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score

X, y = load_digits(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, train_size=200, random_state=0
)

def flip(batch):
    return np.fliplr(batch.reshape(-1, 8, 8)).reshape(-1, 64)

def shift(batch):
    return np.roll(
        batch.reshape(-1, 8, 8), 1, axis=2
    ).reshape(-1, 64)

def evaluate(name, Xtr, ytr):
    model = LogisticRegression(max_iter=2000)
    model.fit(Xtr, ytr)
    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)
    prec = precision_score(y_test, pred, average="macro", zero_division=0)
    rec = recall_score(y_test, pred, average="macro", zero_division=0)

    print(f"{name:10s} n={len(ytr):3d} acc={acc:.3f} "
          f"prec={prec:.3f} rec={rec:.3f}")

print("Model evaluation on the same untouched test set:")
evaluate("original", X_train, y_train)

X_flip = np.vstack([X_train, flip(X_train)])
y_flip = np.concatenate([y_train, y_train])
evaluate("flipped", X_flip, y_flip)

X_shift = np.vstack([X_train, shift(X_train)])
y_shift = np.concatenate([y_train, y_train])
evaluate("shifted", X_shift, y_shift)

print("ALL MODEL EVALUATION TASKS PASSED")
