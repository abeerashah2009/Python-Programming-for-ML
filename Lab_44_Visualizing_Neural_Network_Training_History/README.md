# Lab 44: Visualizing Neural Network Training History

## Objective
Capture and visualize Keras neural network training history using training and validation loss and accuracy curves. Analyze convergence and identify possible overfitting.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12
- TensorFlow CPU: 2.17.0
- Matplotlib: 3.9.2
- NumPy: 1.26.4
- Dataset: Fashion-MNIST

## Model Architecture
- Input: 28 × 28 grayscale images
- Flatten layer
- Dense layer: 128 neurons, ReLU
- Output layer: 10 neurons, Softmax
- Optimizer: Adam
- Loss: Sparse categorical crossentropy
- Epochs: 10
- Validation split: 20%

## Results

| Metric | Result |
|---|---:|
| Final training accuracy | 0.9122 |
| Final validation accuracy | 0.8763 |
| Final training loss | 0.2349 |
| Final validation loss | 0.3545 |
| Accuracy gap | 0.0359 |
| Loss gap | 0.1196 |
| Best validation loss epoch | 7 |

## Visualizations
- `loss.png`: Training and validation loss over epochs.
- `accuracy.png`: Training and validation accuracy over epochs.

## Convergence Analysis
Training loss decreased throughout all ten epochs. Validation loss reached its minimum of 0.3492 at epoch 7, then increased slightly. This suggests mild overfitting during later epochs.

The final training and validation accuracy gap was 3.59%, indicating reasonably good generalization.

## Overfitting Prevention
Possible improvements include:
- Dropout regularization.
- L2 regularization.
- Early stopping with patience of 2 and restored best weights.
- Data augmentation.

## Conclusion
The experiment successfully captured Keras training history and generated loss and accuracy plots. The model achieved 91.22% training accuracy and 87.63% validation accuracy. The best validation loss occurred at epoch 7, suggesting that early stopping could help prevent later overfitting.

## Evidence
- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `evidence/numeric-summary.txt`
- `evidence/convergence-analysis.txt`
