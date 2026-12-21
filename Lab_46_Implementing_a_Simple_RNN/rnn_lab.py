import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import SimpleRNN, Dense
from tensorflow.keras.optimizers import Adam

np.random.seed(42)
tf.random.set_seed(42)

# Task 1: Build Simple RNN
WINDOW = 10

model = Sequential([
    keras.Input(shape=(WINDOW, 1)),
    SimpleRNN(units=10),
    Dense(units=1),
])

model.summary()

# Task 2: Generate sequential sine-wave data
series = np.sin(np.linspace(0, 20 * np.pi, 1000))

X = np.array([
    series[i:i + WINDOW]
    for i in range(len(series) - WINDOW)
])

y = np.array([
    series[i + WINDOW]
    for i in range(len(series) - WINDOW)
])

X = X.reshape((-1, WINDOW, 1))
y = y.reshape((-1, 1))

split = int(len(X) * 0.8)

X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

print("Train:", X_train.shape, y_train.shape)
print("Test: ", X_test.shape, y_test.shape)

# Compile and train
model.compile(
    optimizer=Adam(learning_rate=0.01),
    loss="mean_squared_error"
)

model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=32,
    verbose=0
)

# Task 3: Evaluate
test_mse = model.evaluate(X_test, y_test, verbose=0)
print(f"Test MSE: {test_mse:.6f}")

# Predict five test samples
y_pred = model.predict(X_test[:5], verbose=0)

print("idx  target     prediction")
for i in range(5):
    print(f"{i:<4} {y_test[i,0]:+.4f}   {y_pred[i,0]:+.4f}")
