import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras

tf.keras.utils.set_random_seed(0)

model = keras.Sequential([
    keras.Input(shape=(28, 28)),
    keras.layers.Flatten(),
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

fashion_mnist = keras.datasets.fashion_mnist
(train_images, train_labels), (test_images, test_labels) = fashion_mnist.load_data()

train_images = train_images / 255.0
test_images = test_images / 255.0

history = model.fit(
    train_images, train_labels,
    epochs=10,
    validation_split=0.2
)

history_dict = history.history
acc = history_dict['accuracy']
val_acc = history_dict['val_accuracy']
loss = history_dict['loss']
val_loss = history_dict['val_loss']
epochs = range(1, len(acc) + 1)

plt.figure(figsize=(12, 9))
plt.plot(epochs, loss, 'b-o', label='Training loss')
plt.plot(epochs, val_loss, 'r-s', label='Validation loss')
plt.title('Training and validation loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.savefig('loss.png')
plt.close()

plt.figure(figsize=(12, 9))
plt.plot(epochs, acc, 'b-o', label='Training accuracy')
plt.plot(epochs, val_acc, 'r-s', label='Validation accuracy')
plt.title('Training and validation accuracy')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()
plt.savefig('accuracy.png')
plt.close()

print("epoch loss val_loss")
for i, (l, v) in enumerate(zip(loss, val_loss), 1):
    print(i, round(l, 4), round(v, 4))

print(f"final accuracy: {acc[-1]:.4f}")
print(f"final val_accuracy: {val_acc[-1]:.4f}")
print(f"final loss: {loss[-1]:.4f}")
print(f"final val_loss: {val_loss[-1]:.4f}")
print(f"accuracy gap (train - val): {acc[-1] - val_acc[-1]:.4f}")
print(f"loss gap (val - train): {val_loss[-1] - loss[-1]:.4f}")
print(f"best val_loss epoch: {val_loss.index(min(val_loss)) + 1}")
