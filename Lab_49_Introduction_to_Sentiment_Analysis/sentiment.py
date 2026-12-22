import os
import string
import nltk
import pandas as pd

# NLTK data setup
NLTK_DIR = os.path.expanduser("~/mlenv/nltk_data")
os.makedirs(NLTK_DIR, exist_ok=True)
nltk.data.path.insert(0, NLTK_DIR)

for pkg in ["movie_reviews", "punkt_tab", "stopwords"]:
    nltk.download(pkg, download_dir=NLTK_DIR, quiet=True)

from nltk.corpus import movie_reviews, stopwords
from nltk.tokenize import word_tokenize

# Task 1: Load labeled movie review dataset
df = pd.DataFrame({
    "text": [movie_reviews.raw(f) for f in movie_reviews.fileids()],
    "sentiment": [
        1 if movie_reviews.categories(f)[0] == "pos" else 0
        for f in movie_reviews.fileids()
    ],
})

print("Dataset shape:", df.shape)
print("Sentiment distribution:")
print(df["sentiment"].value_counts())

# Task 1: Text preprocessing
STOP = set(stopwords.words("english"))

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = word_tokenize(text)
    words = [w for w in words if w.isalpha() and w not in STOP]
    return " ".join(words)

df["cleaned_text"] = df["text"].apply(clean_text)
print("Cleaned sample:", df["cleaned_text"].iloc[0][:100])

# Task 1: Train/test split
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    df["cleaned_text"],
    df["sentiment"],
    test_size=0.2,
    random_state=42,
    stratify=df["sentiment"]
)

print("Train:", len(X_train), "Test:", len(X_test))

# Task 2: TF-IDF feature extraction
from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

print("TF-IDF matrix:", X_train_tfidf.shape)

# Task 2: Logistic Regression
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)
print("Model trained")

# Task 3: Predictions
y_pred = model.predict(X_test_tfidf)

samples = [
    "A wonderful, moving film with brilliant acting",
    "A boring, terrible movie and a waste of time"
]

sample_pred = model.predict(
    vectorizer.transform([clean_text(s) for s in samples])
)

for sentence, prediction in zip(samples, sample_pred):
    print("POSITIVE" if prediction == 1 else "NEGATIVE", "->", sentence)

# Task 3: Evaluation
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1-score:", f1_score(y_test, y_pred))

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
