import numpy as np
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input

# Task 1: Build and compile Sequential model
model = Sequential()
model.add(Input(shape=(8,)))
model.add(Dense(12, activation="relu"))
model.add(Dense(8, activation="relu"))
model.add(Dense(1, activation="sigmoid"))

model.summary()
model.compile(
    loss="binary_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

# Task 2: Prepare synthetic training data and train
np.random.seed(42)
X = np.random.rand(100, 8)
Y = np.random.randint(2, size=(100, 1))

model.fit(X, Y, epochs=150, batch_size=10, verbose=0)

# Task 3: Evaluate training and test performance
loss, accuracy = model.evaluate(X, Y, verbose=0)
print(f"Training Loss: {loss:.4f}, Training Accuracy: {accuracy:.4f}")

X_test = np.random.rand(20, 8)
Y_test = np.random.randint(2, size=(20, 1))

test_loss, test_accuracy = model.evaluate(X_test, Y_test, verbose=0)
print(f"Test Loss: {test_loss:.4f}, Test Accuracy: {test_accuracy:.4f}")
