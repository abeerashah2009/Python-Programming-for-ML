# Lab 31: Basic Data Augmentation using Python

## Objectives
- Understand data augmentation and its importance.
- Perform image rotation and horizontal flipping.
- Perform text augmentation using WordNet synonyms.
- Compare machine learning performance with augmented data.

## Tools and Libraries
- Python 3
- Pillow 10.4.0
- NumPy 2.1.1
- OpenCV 4.10.0.84
- NLTK 3.9.1
- scikit-learn 1.5.2

## Task 1: Introduction
Data augmentation creates modified samples from existing data. It can improve model robustness and reduce overfitting when transformations preserve the original labels.

## Task 2: Image Augmentation
- Generated a sample RGB gradient image with a white ellipse.
- Loaded the image using Pillow.
- Rotated the image by 90 degrees.
- Applied horizontal flipping.
- Saved transformed images as PNG files.
- Verified image dimensions and pixel changes using OpenCV.

## Task 3: Text Augmentation
- Downloaded WordNet and OMW-1.4 resources.
- Used NLTK WordNet to find synonyms.
- Replaced two eligible words using a seeded random generator.
- Saved the original and augmented text output.

## Task 4: Model Evaluation
- Used the scikit-learn Digits dataset.
- Trained a baseline Logistic Regression model using 200 training samples.
- Added horizontally flipped copies to create an augmented dataset.
- Also tested one-pixel horizontal shifts.
- Compared accuracy, macro precision, and macro recall on the same untouched test set.

Note: Horizontal flipping can change the meaning of some handwritten digits. Augmentation should preserve labels. The evaluation results are recorded in `evidence/model_evaluation.txt`.

## Project Files
- `make_image.py` - Generates the sample image.
- `augment.py` - Performs rotation and flipping.
- `text_aug.py` - Performs synonym replacement.
- `compare.py` - Compares model performance.
- `sample_image.png` - Original generated image.
- `out_rotated.png` - Rotated image.
- `out_flipped.png` - Horizontally flipped image.
- `requirements.txt` - Python dependencies.
- `evidence/` - Execution outputs and verification results.

## Conclusion
Successfully implemented basic image and text augmentation and compared machine learning performance using original and augmented training data.

**Final Status:** Lab tasks implemented and verified.
