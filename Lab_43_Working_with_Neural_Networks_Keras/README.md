# Lab 43: Working with Neural Networks using Keras

## Objective
Build, train, and evaluate a neural network using TensorFlow Keras Sequential API.

## Environment
- Python 3.12
- TensorFlow 2.17.1
- NumPy
- Keras 3 (included with TensorFlow)

## Task 1: Build a Sequential Model
- Created a Sequential neural network.
- Input layer: 8 features.
- Hidden layers: 12 and 8 neurons using ReLU.
- Output layer: 1 neuron using sigmoid.
- Compiled with binary crossentropy loss and Adam optimizer.
- Total trainable parameters: 221.

## Task 2: Train the Model
- Generated a synthetic dataset containing 100 samples and 8 features.
- Used binary labels.
- Trained for 150 epochs with batch size 10.

## Task 3: Evaluate Performance
- Evaluated training and test datasets.
- Training accuracy in recorded run: 0.7000.
- Test accuracy in recorded run: 0.4500.
- Random labels demonstrate the model's tendency to overfit training data and generalize poorly.

## Project Files
- `nn_lab.py` — Neural network implementation and evaluation.
- `evidence/task-results.txt` — Model summary and execution results.
- `evidence/environment-setup.txt` — Python and package versions.

## Run
```bash
source ~/keras-lab/.venv/bin/activate
python nn_lab.py
```

## Conclusion
Built and trained a Keras Sequential neural network, evaluated training and test performance, and observed overfitting using synthetic random data.
