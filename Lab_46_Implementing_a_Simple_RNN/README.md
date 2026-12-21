# Lab 46: Implementing a Simple Recurrent Neural Network

## Objectives
- Understand Recurrent Neural Network architecture.
- Build a SimpleRNN model using Keras.
- Train the model on sequential data.
- Evaluate predictions on unseen sequence data.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- TensorFlow: 2.17.0
- Keras: 3.16.0
- NumPy: 1.26.4

## Model Architecture
- Input shape: 10 time steps, 1 feature
- SimpleRNN: 10 units
- Dense output: 1 unit
- Total parameters: 131

## Dataset
A sine-wave sequence containing 1,000 values was generated using NumPy.

- Window size: 10
- Training samples: 792
- Testing samples: 198
- Split: 80% training and 20% testing, in chronological order.

## Training Configuration
- Optimizer: Adam
- Learning rate: 0.01
- Loss: Mean Squared Error
- Epochs: 20
- Batch size: 32

## Results

| Metric | Result |
|---|---:|
| Test MSE | 0.000081 |
| Training samples | 792 |
| Testing samples | 198 |
| Total parameters | 131 |

## Analysis
The SimpleRNN successfully learned sequential patterns in the sine-wave dataset. Its predictions closely matched the actual target values. The test MSE of 0.000081 is below the required 0.01 threshold.

## Conclusion
The RNN was successfully implemented, trained, and evaluated using TensorFlow and Keras. This lab demonstrated sequence learning, recurrent hidden states, and next-value prediction.

## Evidence
- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `rnn_lab.py`
- `run.log`
