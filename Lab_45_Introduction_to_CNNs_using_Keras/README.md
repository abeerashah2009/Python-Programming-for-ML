# Lab 45: Introduction to Convolutional Neural Networks using Keras

## Objectives
- Understand CNN architecture and image feature extraction.
- Build a CNN using Keras.
- Train the model on MNIST.
- Evaluate handwritten digit classification performance.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12
- TensorFlow: 2.17.0
- Keras: 3.16.0
- NumPy: 1.26.4
- Dataset: MNIST

## Dataset
- Training images: 60,000
- Testing images: 10,000
- Image size: 28 × 28
- Image channels: 1 (grayscale)
- Pixel values normalized to 0–1.

## CNN Architecture
1. Input: 28 × 28 × 1
2. Conv2D: 32 filters, 3 × 3, ReLU
3. MaxPooling2D: 2 × 2
4. Conv2D: 64 filters, 3 × 3, ReLU
5. MaxPooling2D: 2 × 2
6. Conv2D: 64 filters, 3 × 3, ReLU
7. Flatten
8. Dense: 64 neurons, ReLU
9. Dense: 10 neurons, Softmax

Total parameters: 93,322.

## Training Configuration
- Optimizer: Adam
- Loss: Sparse categorical crossentropy
- Metric: Accuracy
- Epochs: 5
- Batch size: 128

## Results

| Metric | Result |
|---|---:|
| Final training accuracy | 99.17% |
| Final validation accuracy | 98.88% |
| Test accuracy | 98.88% |
| Test loss | 0.0356 |

## Analysis
The CNN successfully learned features from handwritten digit images. Convolutional layers extracted image patterns, while max pooling reduced spatial dimensions. The final test accuracy of 98.88% demonstrates strong classification performance.

## Conclusion
The CNN was successfully implemented and trained using Keras and MNIST. The experiment demonstrated how convolution, pooling, and fully connected layers work together for image classification.

## Evidence
- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `evidence/classification-analysis.txt`
- `cnn_mnist.py`
- `run.log`
