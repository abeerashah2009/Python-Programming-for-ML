# Lab 49: Introduction to Sentiment Analysis with Python

## Objectives

- Understand sentiment analysis.
- Prepare a labeled text dataset.
- Clean and preprocess text using NLTK.
- Extract text features using TF-IDF.
- Train a Logistic Regression sentiment classifier.
- Evaluate predictions using classification metrics.

## Environment

- OS: Ubuntu 24.04
- Python: 3.12.3
- NumPy: 2.5.5
- pandas: 3.1.2
- scikit-learn: 1.5.2
- NLTK: 3.9.1

## Dataset Preparation

Used the NLTK Movie Reviews corpus containing 2,000 reviews:

- 1,000 positive reviews (label 1)
- 1,000 negative reviews (label 0)

Created a pandas DataFrame containing the original review text and sentiment labels.

## Text Preprocessing

Implemented a text-cleaning function that:

1. Converts text to lowercase.
2. Removes punctuation.
3. Tokenizes words using NLTK.
4. Removes English stopwords.
5. Removes non-alphabetic tokens.

## Training and Testing

Used stratified train-test splitting:

- Training samples: 1,600
- Testing samples: 400
- Test size: 20%
- Random state: 42

## TF-IDF Feature Extraction

Used `TfidfVectorizer` with a maximum of 5,000 features.

Training data was used to fit the vectorizer, and the test data was transformed separately to avoid data leakage.

Training feature matrix: 1600 × 5000.

## Logistic Regression Model

Trained a Logistic Regression classifier with `max_iter=1000`.

The model successfully learned from the TF-IDF training features.

## Evaluation Results

| Metric | Result |
|---|---:|
| Accuracy | 0.8475 |
| Precision | 0.8294 |
| Recall | 0.8750 |
| F1-score | 0.8516 |

### Custom Predictions

- "A wonderful, moving film with brilliant acting" → POSITIVE
- "A boring, terrible movie and a waste of time" → NEGATIVE

## Analysis

The classifier achieved 84.75% accuracy on the test dataset. Recall of 87.50% indicates that the model identified a high proportion of actual positive reviews.

The precision and F1-score demonstrate a reasonable balance between positive prediction quality and detection performance.

## Conclusion

The lab successfully demonstrated a complete sentiment analysis workflow using NLTK, TF-IDF, and Logistic Regression. The model classified custom review examples correctly and achieved an accuracy of 84.75% on the held-out test dataset.

## Evidence

- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `sentiment.py`
- `run.log`
